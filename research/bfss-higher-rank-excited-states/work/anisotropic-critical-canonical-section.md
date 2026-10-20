# Canonical critical section with metric action

Date: 2026-10-20. Batch: 068. The unit [ENTRY](../ENTRY.md) was reread in full during this batch.

This note constructs the exact canonical section chart needed to use a symplectic inverse of the actual tail map. Its transverse action agrees with the metric action up to a small relative correction. It retains the original child angle up to an explicit small correction and preserves the clockwise transverse convention.

The ingredients are the exact mixed completion from the [bulk note](anisotropic-critical-bulk-derivative.md), the exact \(P_n,Q_n\) frame and connection estimates accepted in the [child-gauge note](anisotropic-critical-tail-child-gauge.md), and the [incoming bridge weights](anisotropic-critical-intermediate-bridge.md). The purpose here is to complete the coordinate argument at shrinking detuning, rather than to repeat a flight estimate.

## Scale and physical normalization

Write

$$
v\asymp\kappa^2,\qquad
\kappa=\widehat\kappa_n,\qquad
M\kappa\le d=|e/a-r_n|\le h=\kappa^{3/4},
\qquad
L(d)=1+\frac{\kappa}{d^2}.
\tag{1}
$$

The fixed \(M\) is sufficiently large. All critical scalar variables lie in positive compact sets, and physical radial speed has a positive margin comparable to \(v\). A symbol \(P(n)\) denotes a fixed polynomial, enlarged finitely many times.

Use the physical canonical pairs

$$
z=(u,p_u)^T,\qquad p_u=4u',\qquad
p_{\rm old}=2e',\qquad
K_{\rm old}=\frac{8a_{\rm old}^3}{3\alpha},
\qquad
H_c(K)=4a(K)^4,\qquad
\omega_c=H_c'=2a\alpha.
\tag{2}
$$

The old child angle is \(\beta\). Put \(c_n=2\alpha n\) and define the symplectic matrix

$$
D(K)=
\begin{pmatrix}
(2\sqrt{a(K)c_n})^{-1}&0\\
0&2\sqrt{a(K)c_n}
\end{pmatrix}.
\tag{3}
$$

For a frozen child parameter \(K\), set

$$
r=\frac e{a(K)},\qquad
H_n(r)=Q_n(r)^{1/2},\qquad
T_{\rm f}(e,K,\beta)
=D(K)P_n(r,\beta)H_n(r)^{-1}.
\tag{4}
$$

Thus \(\det T_{\rm f}=1\). If the frozen parameter equals the physical child parameter, the formula

$$
z=T_{\rm f}Z,\qquad
Z=\sqrt{2I_{\rm f}}\,v_\theta,\qquad
v_\theta=(\cos\theta,-\sin\theta)^T
\tag{5}
$$

means exactly \(Z=2U\), where \(U=Q_n^{1/2}P_n^{-1}X\) is the metric vector. Consequently

$$
I_{\rm f}=2I_{\rm met}
\tag{6}
$$

at matching parameters. The factor two is part of the canonical normalization.

## Exact folded completion

For \(i=e,K,\beta\), define

$$
C_i(e,K,\beta,Z)
=\frac12 Z^TT_{\rm f}^T\mathsf J
(\partial_iT_{\rm f})Z,
\qquad
\mathsf J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
\tag{7}
$$

The new folded child action is denoted \(K_{\rm f}\). In every occurrence of the frozen parameter in (4) and (7), use \(K=K_{\rm f}\). Define the full map by

$$
\boxed{
z=T_{\rm f}Z,\qquad
p_{\rm old}=p+C_e,\qquad
K_{\rm old}=K_{\rm f}+C_\beta,\qquad
B=\beta+C_K,\qquad e_{\rm new}=e.
}
\tag{8}
$$

Here \(\beta\) is determined implicitly by the equation for \(B\). The estimates below make this equation invertible uniformly on the critical tube.

The map (8) is exactly symplectic. With the symmetric transverse Liouville form

$$
\lambda_\perp=\frac12(p_u\,du-u\,dp_u),
$$

the pullback of the physical Liouville form is

$$
\begin{aligned}
\lambda_{\rm old}
&=p\,de+K_{\rm f}\,d\beta
+I_{\rm f}\,d\theta-C_K\,dK_{\rm f}\\
&=p\,de+K_{\rm f}\,dB+I_{\rm f}\,d\theta
-d(K_{\rm f}C_K).
\end{aligned}
\tag{9}
$$

This identity includes the mixed derivatives of the frame. Fiberwise symplecticity alone is not being used as a substitute for the completion.

The folded carrier gives \(C_\beta=O(P(n)I_{\rm f})\). Its leading rotational contribution is \(-nI_{\rm f}\). The exact \(C_\beta\) includes the metric anisotropy, so an equality \(K_{\rm f}=K_{\rm old}+nI_{\rm f}\) is not assumed.

At fixed physical section \(e=e_*\), restrict to the energy surface and solve for \(p\) on the positive-speed branch. Equations (8)–(9) give exactly

$$
\boxed{
\omega_{\rm section}
=dI_{\rm f}\wedge d\theta+dK_{\rm f}\wedge dB.
}
\tag{10}
$$

Let \(K_H\) satisfy \(H_c(K_H)=H_{\rm tot}\), and set

$$
\iota=\frac{I_{\rm f}}{v^2},\qquad
k_{\rm f}=\frac{K_{\rm f}-K_H}{v^2}.
$$

Then

$$
\omega_{\rm section}
=v^2(d\iota\wedge d\theta+dk_{\rm f}\wedge dB).
\tag{11}
$$

The additive centering by \(K_H\) has no effect on (11).

## Connection and conversion bound

The exact frame estimates imply

$$
\begin{aligned}
|C_\beta|&\le P(n)I_{\rm f},\\
|C_e|&\le C I_{\rm f}\left(n^{-1}+\kappa/d^2\right),\\
|C_K|&\le P(n)I_{\rm f}L(d).
\end{aligned}
\tag{12}
$$

A fixed number of transverse-angle derivatives preserves these bounds. Fixed child-angle derivatives cost at most a polynomial in \(n\). One \(e\) or \(K\) derivative of a connection is bounded by

$$
P(n)I_{\rm f}\left(1+\frac{\kappa}{d^3}\right)
\tag{13}
$$

when the connection in (12) has its strongest parameter singularity; the same conservative bound covers the other connections.

The strongest term in \(C_e\) or \(C_K\) is produced by differentiating \(Q_n^{-1/2}\). Its quadratic coefficient is independent of the old child angle. Indeed, the \(P_n\) matrices cancel from that term using \(P_n^T\mathsf JP_n=\mathsf J\). The remaining terms contain \(P_n^{-1}\partial_rP_n\) and the physical normalization; their fixed child derivatives are polynomially bounded without the \(\kappa/d^2\) singularity. In particular,

$$
|\partial_\beta C_e|+|\partial_\beta C_K|
\le P(n)I_{\rm f}.
\tag{14}
$$

Conjugation by \(Q_n^{-1/2}\) is bounded because \(\kappa/d\le1/M\). The finite-period definition and the analytic monodromy logarithm control the parameter derivatives of \(P_n\), while the accepted exact metric estimate supplies the displayed singular factors. Thus (12)–(14) concern the exact frame, not just a leading Weber matrix.

The small parameters needed for the implicit map and its first derivatives are

$$
P(n)v^2L(d)\to0,\qquad
P(n)v^2\left(1+\frac{\kappa}{d^3}\right)\to0.
\tag{15}
$$

Both hold down to \(d=M\kappa\). They control the inverse maps for \((K_{\rm old},\beta)\) and \((K_{\rm f},B)\), including their first mixed derivatives.

To compare with the physical metric vector, evaluate that vector using \(K_{\rm old}\) at the same physical point. Since

$$
K_{\rm old}-K_{\rm f}=C_\beta=O(P(n)I_{\rm f}),
$$

the parameter change in the frame gives

$$
\boxed{
\frac{I_{\rm f}}{2I_{\rm met}}-1
=O\!\left(P(n)v^2L(d)\right),\qquad
\theta-\vartheta
=O\!\left(P(n)v^2L(d)\right),\qquad
B-\beta=O\!\left(P(n)v^2L(d)\right).
}
\tag{16}
$$

Here \(\vartheta\) is the old clockwise metric angle. These are fixed-\(e\) coordinate comparisons. Their first derivatives in normalized scalar coordinates and in either angle obey the same bounds, with a possibly enlarged polynomial. Parameter derivatives introduce (13), but normalized action derivatives supply a factor \(v^2\); (15) absorbs the resulting products.

The scalar Jacobian is nonsingular on the positive-speed compact set. For example the energy calculation below gives \(\partial_c k_{\rm f}=-2c/\omega_c+o(1)\). Thus the stated first-derivative bounds may be read in either the normalized physical metric chart or the canonical section chart.

## Physical speed from the exact energy

Write \(H_2(e,K,\beta,z)\) for the quadratic transverse Hamiltonian. Frozen reducibility gives the exact identity

$$
H_2(e,K_{\rm f},\beta,T_{\rm f}Z)
+\omega_c(K_{\rm f})C_\beta
=\Omega_{\rm f}(e,K_{\rm f})I_{\rm f},
\tag{17}
$$

where

$$
\Omega_{\rm f}=a(K_{\rm f})\,\omega_n(e/a(K_{\rm f})),
\qquad
|\Omega_{\rm f}|\le Cd.
\tag{18}
$$

Thus \(\Omega_{\rm f}\) is the signed physical folded frequency. The dimensionless logarithm frequency alone would miss the factor \(a\).

Keep physical speed \(s=p_{\rm old}/2\). Substitution of (8) and (17) into the exact energy gives

$$
\boxed{
s^2+H_c(K_{\rm f})+\Omega_{\rm f}I_{\rm f}+R_4=H_{\rm tot},
}
\tag{19}
$$

with

$$
\begin{aligned}
R_4={}&H_c(K_{\rm f}+C_\beta)-H_c(K_{\rm f})
-\omega_c(K_{\rm f})C_\beta\\
&+H_2(e,K_{\rm f}+C_\beta,\beta,T_{\rm f}Z)
-H_2(e,K_{\rm f},\beta,T_{\rm f}Z)+u^4.
\end{aligned}
\tag{20}
$$

The radial connection \(C_e\) has canceled exactly from (19): physical kinetic energy is \(s^2=(p+C_e)^2/4\). It must not be counted once in this kinetic energy and then added again as a speed error.

The remainder and its fixed phase derivatives satisfy

$$
R_4=O(P(n)I_{\rm f}^2).
\tag{21}
$$

For the child-energy Taylor remainder, use \(C_\beta=O(P(n)I_{\rm f})\). For the quadratic difference, differentiate at fixed physical \(z\):

$$
\partial_K H_2(e,K,\beta,z)
=8a a_K\operatorname{cn}(\beta/\alpha)^2u^2,
\qquad
u^2=O(I_{\rm f}/n).
\tag{22}
$$

Equation (22), multiplied by \(C_\beta\), has the required quartic size. The quartic potential is smaller. Substitution of the implicit \(\beta(B)\) preserves (21) by (14)–(15).

One physical parameter derivative of (21) is bounded by
\(P(n)I_{\rm f}^2L(d)\); the additional normalized derivatives needed here remain small by (15). In particular all first partial derivatives used below, and their first normalized scalar or angular derivatives, are controlled.

Let \(c=s/v\). Differentiating (19) at fixed \(e\), in the exact canonical section coordinates, yields

$$
\boxed{
\begin{aligned}
c_\iota&=-\frac{\Omega_{\rm f}}{2c}+O(P(n)v^2)
=O(d+P(n)v^2),\\
c_{k_{\rm f}}&=-\frac{\omega_c}{2c}+O(P(n)v^2),\\
c_\theta&=O(P(n)v^2),\qquad
c_B=O(P(n)v^2).
\end{aligned}
}
\tag{23}
$$

The folded frequency has a physical \(K\)-derivative of polynomial size; it is multiplied by \(I_{\rm f}=O(v^2)\) in the second line. No smallness of that derivative by itself is asserted.

Equation (19) also gives \(K_{\rm f}-K_H=O(v^2)\), although \(K_{\rm old}-K_H=O(P(n)v^2)\) can contain the folded carrier term \(nI_{\rm f}\). Formula (23) is stronger than the coarse bounds

$$
c_\iota=O(d+v\kappa/d^2)+O(P(n)v),\quad
c_\theta=O(v\kappa/d^2)+O(P(n)v),\quad
c_B=O(P(n)v).
\tag{24}
$$

In particular the phase-to-physical-action \(O(M^{-1})\) oscillation from a raw endpoint action is absent from the canonical energy derivative: the metric action is retained and (17) supplies the exact cancellation.

## Intrinsic section by short actual transport

Fix an intrinsic section \(r_*=e/a_{\rm old}\), and put \(e_*=a_Hr_*\). Map this section to \(e=e_*\) by the short actual Hamiltonian flow on the same energy surface. The map can use positive or negative time according to the state. A positive radial speed margin makes it uniquely defined in a small neighborhood of the section.

The energy gives \(a_{\rm old}-a_H=O(P(n)v^2)\), so

$$
|e-e_*|=O(P(n)v^2)
\tag{25}
$$

with the familiar \(n^2v^2\) bound included in the polynomial. Its first normalized scalar and angle derivatives have the same size. Since

$$
r_t=\frac{s-r a_t}{a}\asymp v,
\qquad
ra_t=O(P(n)v^2),
$$

the implicit section equation gives a transport time

$$
|\tau|+\|D\tau\|=O(P(n)v).
\tag{26}
$$

Here \(D\) is any one local normalized scalar or angular derivative. The detuning changes by \(O(P(n)v^2)\), which is \(o(d)\) throughout (1).

For completeness, the rescaled actual coordinate equations on this short segment have the bounds

$$
c_t=O(P(n)v),\qquad
\frac{(I_{\rm met})_t}{I_{\rm met}}=O(P(n)vL(d)),
$$

$$
\vartheta_t=O(d+P(n)vL(d)),\qquad
\beta_t=O(P(n)).
\tag{27}
$$

The local completed folded-child coordinate additionally obeys \((k_{\rm f})_t=O(P(n)v)\). To see the absence of \(L(d)\) here, differentiate the completed Hamiltonian in \(B\): \(K_{{\rm f},t}=-s(C_e)_B-(R_4)_B\). Equation (14) gives \((C_e)_B=O(P(n)I_{\rm f})\), while (21) controls the remainder.

Their first normalized scalar and angular derivatives have the same conservative sizes. The slow logarithm rotation is skew and does not enter the action equation. The \(\kappa/d^2\) term comes from the metric connection multiplied by \(r_t=O(v)\). Differentiating the coefficients along the segment adds a parameter factor controlled by its length and by (15). Integrating the finite variational equations over (26) therefore gives

$$
\begin{aligned}
\Delta c,\ \Delta k_{\rm f}&=O_{C^1}(P(n)v^2),\\
\Delta\log I_{\rm met}&=O_{C^1}(P(n)v^2L(d)),\\
\Delta\vartheta&=O_{C^1}(P(n)[vd+v^2L(d)]),\\
\Delta\beta&=O_{C^1}(P(n)v).
\end{aligned}
\tag{28}
$$

This is a short local transport estimate; no long incoming-tail derivative theorem is invoked.

Pull back the fixed-\(e\) canonical chart (8) by this actual section map. Hamiltonian section transport preserves the reduced symplectic form, so (10)–(11) hold exactly on the intrinsic section as well. The pulled-back coordinates satisfy

$$
\boxed{
\begin{aligned}
I_{\rm f}/(2I_{\rm met})-1
&=O_{C^1}(P(n)v^2L(d)),\\
\theta-\vartheta
&=O_{C^1}(P(n)[vd+v^2L(d)]),\\
B-\beta&=O_{C^1}(P(n)v).
\end{aligned}
}
\tag{29}
$$

Physical speed on the original intrinsic section differs from physical speed on the fixed section by \(O_{C^1}(P(n)v^2)\). Hence (23), with that additional remainder and detuning changed by \(O(P(n)v^2)\), still applies. In particular it implies all three coarse bounds requested in (24).

These local estimates also specify their effect on a large tangent vector. If

$$
|D\iota|\le A,\qquad |Dk_{\rm f}|\le K,\qquad
v(|D\theta|+|DB|)\le C,
$$

then the short-section correction obeys

$$
\begin{aligned}
|D\Delta c|+|D\Delta k_{\rm f}|
&\le P(n)\,[v^2(A+K)+v],\\
|D\Delta\log I_{\rm met}|
&\le P(n)\,[v^2L(d)(A+K)+vL(d)],\\
v|D\Delta\vartheta|
&\le P(n)\,[(v^2d+v^3L(d))(A+K)+vd+v^2L(d)],\\
v|D\Delta\beta|
&\le P(n)\,[v^2(A+K)+v].
\end{aligned}
$$

At \(h\), all these right sides tend to zero for the incoming weights \(A=O(1+P(n)\epsilon_n/h^3)\), \(K=O(1+P(n)\epsilon_n/h^2)\) used below. At \(d=M\kappa\), they still tend to zero if \(A+K=O(P(n)/v)\), since \(vL(M\kappa)=O(\kappa/M^2)+O(v)\). Thus a phase derivative of order \(1/v\), or a slow derivative as large as a polynomial times \(1/v\) at the inner endpoint, does not invalidate the short-section conversion.

## Relation to the completed unfolded chart

Let

$$
T_{\rm u}(e,K,\beta)=T_{\rm f}(e,K,\beta)R(-n\beta).
\tag{30}
$$

Perform the exact mixed completion with this unfolded frame, giving
\((I_{\rm u},\phi_{\rm u},K_{\rm u},B_{\rm u})\). Then make the exact canonical resonance change

$$
\theta_{\rm u}=\phi_{\rm u}-nB_{\rm u},\qquad
K_{{\rm u},\rm fold}=K_{\rm u}+nI_{\rm u}.
\tag{31}
$$

The pair in (31) is the completed unfolded chart used by the bridge. It need not coincide exactly with \((K_{\rm f},\theta)\) from the direct folded completion.

Write \(Z_{{\rm u},\rm fold}=R(-nB_{\rm u})Z_{\rm u}\). At the same physical state,

$$
z=T_{\rm f}(e,K_{\rm u},\beta)
R(n(B_{\rm u}-\beta))Z_{{\rm u},\rm fold}.
\tag{32}
$$

The rotation in (32) is small because \(B_{\rm u}-\beta=C_K^{\rm u}=O(P(n)I_{\rm u}L)\), while
\(K_{\rm u}=K_{{\rm u},\rm fold}-nI_{\rm u}\). Comparing (32) with (8) gives

$$
\boxed{
\begin{aligned}
I_{\rm f}-I_{\rm u}&=O(P(n)I_{\rm u}^2L),\\
K_{\rm f}-K_{{\rm u},\rm fold}&=O(P(n)I_{\rm u}^2L),\\
\theta-\theta_{\rm u}&=O(P(n)I_{\rm u}L),\\
B-B_{\rm u}
&=O\!\left(P(n)I_{\rm u}^2[1+\kappa/d^3]\right).
\end{aligned}
}
\tag{33}
$$

For the second line, differentiate the carrier in (30):

$$
C_\beta^{\rm u}
=C_\beta^{\rm f}
+nI_{\rm u},
\tag{34}
$$

where the folded quadratic expression on the right is evaluated at the same frozen parameter and the vector \(R(-n\beta)Z_{\rm u}\). Thus the leading \(nI_{\rm u}\) contribution cancels exactly in comparing the old child actions. The remaining differences come from changing the parameter by \(O(P(n)I_{\rm u})\) and the vector by a relative \(O(P(n)I_{\rm u}L)\). They are \(O(P(n)I_{\rm u}^2L)\); the small coefficient in (15) absorbs the implicit occurrence of \(K_{\rm f}\).

For the last line of (33), the same comparison is made in \(C_K\). Its parameter derivative costs \(1+\kappa/d^3\), while \(L^2\le C(1+\kappa/d^3)\) on (1). These arguments also prove the corresponding first derivatives in normalized scalar variables and phases. Common transport to an intrinsic section preserves the stated bounds, up to the already displayed short-transport corrections.

## Preservation of the incoming weight

At the outer section \(d=h\), normalize the folded unfolded-child action by
\(k_{\rm u}=(K_{{\rm u},\rm fold}-K_H)/v^2\). Suppose

$$
|D\iota_{\rm u}|\le C+P(n)\epsilon_n/h^3,\qquad
|Dk_{\rm u}|\le C+P(n)\epsilon_n/h^2,
$$

$$
v|D\theta_{\rm u}|+v|DB_{\rm u}|\le C,
\qquad
\epsilon_n=e^{-\gamma n},\quad
3\pi/4<\gamma<\pi.
\tag{35}
$$

After dividing the action differences in (33) by \(v^2\), their local first derivatives are bounded by \(P(n)v^2L(h)\). Therefore their derivatives along the family are at most

$$
P(n)\left[
v^2L(h)\left(1+\frac{\epsilon_n}{h^3}\right)
+vL(h)
\right]=o_n(1).
\tag{36}
$$

Indeed \(vL(h)=O(\kappa^{3/2})\), and
\(v^2L(h)\epsilon_n/h^3=O(\epsilon_n\kappa^{5/4})\), up to smaller terms. The weighted phase differences also tend to zero. Thus the direct folded chart preserves the incoming bounds

$$
\boxed{
|D\iota|\le C+P(n)\epsilon_n/h^3,\qquad
|Dk_{\rm f}|\le C+P(n)\epsilon_n/h^2,\qquad
v|D\theta|+v|DB|\le C.
}
\tag{37}
$$

For data stated first in normalized speed, (19) gives the same child-action weight: its principal differential is

$$
Dk_{\rm f}
=-\frac{2c}{\omega_c}Dc
-\frac{\Omega_{\rm f}}{\omega_c}D\iota
+\text{smaller terms}.
\tag{38}
$$

At \(d=h\), the coefficient of \(D\iota\) is \(O(h)\). Consequently \(D\iota=O(1+\epsilon_n/h^3)\) contributes only \(O(1+\epsilon_n/h^2)\) to \(Dk_{\rm f}\). This is the cancellation that would be lost by assigning the same action and speed weight.

The bridge also uses a subsequent quadratic normal-form flow. Undoing that flow before applying (33) preserves these distinct weights. Its generator is \(pI f\), with slow part \(f_{\rm s}=O(P(n)\epsilon_n/h^3)\) and fast part \(f_{\rm f}=O(P(n)\epsilon_n/h^2)\). The slow part is independent of \(B\). Hence its normalized \(I\) correction has size \(P(n)v\epsilon_n/h^3\), whereas its normalized folded-child correction has size \(P(n)v\epsilon_n/h^2\). A phase derivative of order \(1/v\) produces precisely the two errors allowed in (35). Scalar feedback is absorbed by \(P(n)v\epsilon_n/h^3=o(1)\). The regular part and the differentiated displaced-section correction have the already accepted bridge bounds. Thus no extra \(h^{-1}\) is introduced into the \(k_{\rm f}\) column by this endpoint conversion.

## Scope

Equations (8)–(11) give an exact canonical chart, and (29) gives its comparison with the physical metric coordinates on an intrinsic section. The physical-speed identity (19) and derivative block (23) retain the cancellation of the radial connection. Equations (33)–(38) connect this chart with the bridge's completed unfolded chart and its distinct incoming action weights.

This construction keeps metric action. It does not substitute the oscillatory physical action \(J_{\rm phys}\) for \(I_{\rm f}\), and it does not infer weighted equivalence from a merely small unweighted endpoint change. The resulting symplectic chart is suitable for a separate actual-tail inverse argument; that dynamical argument is not proved in this note.
