# Stationary contact source family

Date: 2026-10-14. Batch: 042. Status: a concrete fixed-energy source family, uniform shape and momentum bounds, exact scalar-flow jets, and a quantitative nonzero passage lower bound. The source estimates below are proved here; the complete selected remainder is established in [the retained passage proof](stationary-contact-retained-passage.md), and [the local Schur correction](local-stationary-schur-correction.md) realizes the resulting jet by an exact local physical stationary family. The derivation awaits independent review. The unit [ENTRY](../ENTRY.md) was reread in full.

The transverse width is fixed before $h\to0$. The normal momentum, scalar trajectory, source inclusion and contact coefficient vary with the transverse shape. No unweighted approximation of the true scalar propagator by its central frozen value is used.

## Central datum

Fix $R_0>0$ and $E>FR_0$, where $F=2\sqrt2$, and put

$$
a_0=R_0/\sqrt2,\qquad \nu_0=\sqrt{2(E-FR_0)}.
\tag{1}
$$

Choose $\epsilon_0>0$ satisfying

$$
\epsilon_0\le
\min\left\{\frac{R_0}{4},\frac{R_0}{4\sqrt3},
\frac{E-FR_0}{4F}\right\}.
\tag{2}
$$

For $|R-R_0|,|C|\le\epsilon_0$, the short lengths

$$
a=R/\sqrt2+\sqrt{3/2}\,C,\qquad
b=R/\sqrt2-\sqrt{3/2}\,C
\tag{3}
$$

are bounded below by $R_0/(2\sqrt2)$. Define

$$
g_C=1+C^2/R^2,\qquad
\nu_E(R,C)=\sqrt{\frac{2(E-FR)}{g_C}},\qquad
v_E=g_C\nu_E,\qquad
\alpha=\frac34\left(\frac1a+\frac1b\right),\qquad
\kappa=\alpha v_E^2.
\tag{4}
$$

The normal root, velocity, $\alpha$ and $\kappa$ have positive lower bounds and bounded derivatives of every fixed order on this compact set. For example $\nu_E\ge\nu_0/\sqrt2$. All constants below may depend on the fixed compact set and $E$.

Take a fixed real $g\in C_c^\infty((-1,1)^2)$ with $\|g\|_2=1$, odd in its second variable, and support in $1/4<|c|<3/4$. For a fixed $0<\epsilon\le\epsilon_0$, set

$$
g_\epsilon(R,C)=\epsilon^{-1}
g\left(\frac{R-R_0}{\epsilon},\frac C\epsilon\right).
\tag{5}
$$

Then

$$
\|g_\epsilon\|_2=1,\qquad
\|\partial_{R,C}^\beta g_\epsilon\|_2
=\epsilon^{-|\beta|}\|\partial^\beta g\|_2.
\tag{6}
$$

Use the exact aspect-adapted, Hilbert--Schmidt unit coefficient $T(R,C,\omega)$ from [the flowbox source](stationary-contact-flowbox.md#fixed-type-source), including $\Lambda=(6,6,6,0)$, $\sigma=(6,0,0)$, the complete Cartan module and the physical conjugation sign $-1$. On the central oriented-ray parameter space put

$$
a_{E,\epsilon}(R,C,\omega)
=|S^7|^{-1/2}g_\epsilon(R,C)T(R,C,\omega).
\tag{7}
$$

Its squared Hilbert--Schmidt norm, integrated in $dR\,dC\,d\omega$, is exactly one. Its central principal momenta are

$$
p_R=p_C=0,\qquad q=0,\qquad
p_q=\nu_E(R,C)\omega.
\tag{8}
$$

This is fixed-energy data. It has no independent longitudinal energy envelope. The smooth angular coefficient is retained through the focus. In particular, (7) is not a constant-polarization beam with an independently chosen impact parameter.

The two supports in $C$ implement the compensated Weyl condition by reflection with the original transported discrete action. On the body-coordinate cover they are disjoint. The physical quotient normalization is the same fixed normalization as in the existing direct multiplicity lift. The sign relation cannot cancel the norm of an outgoing coefficient pointwise on these two disjoint transverse supports.

## Actual scalar flow

Rotational invariance keeps the normal position and momentum on the line $\mathbb R\omega$ for the central principal data (8). Write $q=x\omega$, $p_q=p\omega$, $P=p_R$, $Q=p_C$, and $M=Cp-xQ$. The incoming scalar Hamiltonian is exactly

$$
H_T^0=\frac12\left(P^2+Q^2+p^2+\frac{M^2}{R^2}\right)
+FR+\delta(R,C,x),
\quad
\delta=\sqrt{a^2+\tfrac32x^2}
+\sqrt{b^2+\tfrac32x^2}-a-b.
\tag{9}
$$

At $x=P=Q=0$, its momentum derivatives and normal speed are

$$
\dot P=A_R=\frac{C^2\nu_E^2}{R^3}-F,\qquad
\dot Q=A_C=-\frac{C\nu_E^2}{R^2},\qquad
\dot x=v_E.
\tag{10}
$$

One must distinguish $\dot Q$ from $\ddot C$. In fact,

$$
\dot C=Q-\frac{xM}{R^2},\qquad
\ddot C\big|_{t=0}=B_C
=-\frac{C\nu_E^2(1+g_C)}{R^2}.
\tag{11}
$$

The anti-symplectic involution

$$
(R,C,x,P,Q,p)\longmapsto(R,C,-x,-P,-Q,p)
\tag{12}
$$

preserves (9) and fixes its initial data. Uniqueness therefore gives exact time parity: $R,C,p$ are even, and $x,P,Q$ are odd. Uniform Taylor bounds on the compact initial set give

$$
\begin{aligned}
R(t)&=R+\tfrac12A_Rt^2+O(t^4),&
C(t)&=C+\tfrac12B_Ct^2+O(t^4),\\
P(t)&=A_Rt+O(t^3),&Q(t)&=A_Ct+O(t^3),\\
x(t)&=v_Et+O(t^3),&p(t)&=\nu_E+O(t^2).
\end{aligned}
\tag{13}
$$

The estimates hold after any fixed number of derivatives in the central parameters. Along this exact incoming trajectory,

$$
\delta(\gamma_T(t))=\kappa(R,C)t^2+O(t^4),\qquad
\int_0^t\delta(\gamma_T(s))\,ds
=\frac{\kappa(R,C)t^3}{3}+O(t^5).
\tag{14}
$$

There is no quartic term in the displayed phase. The shape part of $J(R(t),C(t),\omega)-J(R,C,\omega)$ is $O(t^2)$, with uniform derivatives. The rotation of the physical axis is represented by its actual moving-frame connection and is not part of this shape-only statement.

## Incoming realization

Transport the central Lagrangian (8) backward by the actual scalar Hamilton flow to the regular incoming section, and use the scalar action and half-density transport associated with this canonical map. Its finite-angular Cartesian realization is the regular Fourier--Bessel, equivalently oscillatory-sphere, construction through the focus. The scalar phase is the Hamilton action of (9); it is not $\nu_0\omega\cdot q$ with the shape frozen.

For $\rho=h^{5/16}$, the incoming principal momenta are therefore

$$
P(-\rho)=-A_R\rho+O(\rho^3),\qquad
Q(-\rho)=-A_C\rho+O(\rho^3).
\tag{15}
$$

In particular $P(-\rho)=F\rho+O(\rho^3)$ at $C=0$. Prescribing zero incoming shape momentum would change the central source. The $O(h)$ momentum width in (6) is measured relative to the transported central Lagrangian, not relative to zero at the incoming endpoint.

Apply the positive-root and positive physical-flux normalization from [the Poisson construction](stationary-contact-poisson-map.md), including its internal subprincipal transport and both physical Cauchy rows. Restore the original finite-source, density, oscillator, angular, Weyl and dressed endpoint maps through the stated reconstruction order. This defines the physical Poisson jet associated with (7). It does not assume that a residual Poisson jet has already been corrected to an exact physical stationary solution.

For every fixed graph order $N$, the central source obeys

$$
\sum_{|\beta|+j\le N}
\|(hD_{R,C})^\beta\nabla_\omega^j a_{E,\epsilon}\|
\le C_{N,\epsilon},\qquad
\|(hD_{R,C})^\beta a_{E,\epsilon}\|
\le C_{\beta,\epsilon}h^{|\beta|}.
\tag{16}
$$

These follow from (6), smoothness of $J$ on the compact set and the fixed finite angular representation. Semiclassical Cartesian derivatives of the regular finite partial waves are bounded on the fixed nonzero normal-momentum annulus; the singular radial Casimir is kept in that regular solution. The scalar canonical transport preserves the finite graph class on the fixed compact phase neighborhood. In coordinates following that transport, (16) remains the source graph bound. In physical coordinates, the central momenta are replaced by (13), which remain uniformly bounded. Fixed fast occupation also bounds every required finite oscillator moment. Thus the family introduces no negative power of $h$ into a passage estimate formulated in these semiclassical graphs. Constants may grow as $\epsilon\downarrow0$; $\epsilon$ is fixed first.

No slow derivative of $g_\epsilon$ enters the order-$h^{4/3}$ coefficient in these transported coordinates. For the positive affine normal root $r_j$, implicit differentiation of (9) gives

$$
\partial_P r_j=-P/\partial_pH_j^0,\qquad
\partial_Q r_j=-\bigl(Q-xM/R^2\bigr)/\partial_pH_j^0.
\tag{16a}
$$

Both vanish at the central section and are $O(t)$ along (13). Their common classical transport is already retained in the incoming and outgoing scalar identifications. The difference between the $T$ and $D$ scalar shape flows has momentum order $t^3$ and position order $t^4$, because their potential difference is $\delta=O(x^2)$; its action on $g_\epsilon$ therefore acquires the linear vertex and is $O_\epsilon(t^5)$. The order-$h$ off-occupation root symbol is the momentum-independent vertex $O(x)$ times a smooth positive-root factor. Its $P,Q$ derivatives are $O(t^2)$, so Weyl differentiation of the source contributes $O_\epsilon(ht^2)$, not a constant $h\partial_{R,C}g_\epsilon$ term. The moving-axis coefficient of $Q$ is proportional to $-x\mathcal T/R^2$; the other regular diagonal connection and scalar quantum corrections produce at most $O_\epsilon(h|t|)$ in the source amplitude, which also acquires an $O(t)$ transition vertex. A derivative of a smooth order-$h^2$ off-occupation symbol costs an additional $h$. These bulk derivative contributions are bounded conservatively by $O_\epsilon(h\rho^2+\rho^6)$. Endpoint principal flux factors can themselves contain $h\rho\partial_{R,C}g_\epsilon$ terms; these are retained and matched in both Cauchy rows, not discarded as a small physical-state error. After this matching the endpoint remainder has the stated $O_\epsilon(h^2\rho^{-2})$ bound. The only first angular correction has the singular factor $h/|x|$; it differentiates $T$ alone because $\Delta_S(g_\epsilon T)=g_\epsilon\Delta_ST$. Thus, after the common scalar transport, the coefficient below acts by multiplication on the fixed shape envelope.

## Variable contact coefficient

Let $\mathsf K_E(R,C)$ denote the complete selected order-$h^{4/3}$ coefficient in the positive-flux source convention, with its full finite contact jets and covariant angular action retained. The detector and source stabilizer embedding are smoothly identified with their central fibers. At the central shape its [calculated Gram](stationary-contact-clifford-angular-symbol.md#cubic-coefficient) is

$$
\mathsf K_E(R_0,0)^*\mathsf K_E(R_0,0)=m_0^2 I_\sigma,
\qquad
m_0^2=\frac{4\lambda_0\chi c_0^2}{\nu_0^2\kappa_0^{2/3}},
\tag{17}
$$

where $\lambda_0=4/a_0^3$, $\chi=3/2$, $c_0=3^{-1/6}\Gamma(1/3)$ and $\kappa_0=3\nu_0^2/(2a_0)$.

At $C\ne0$ the contact axis connection contains $C\nu_E\mathcal T_\omega/R^2$. Its Cartan rotation terms need not vanish in the detector. They must be included in $\mathsf K_E(R,C)$, rather than excluded using the central Cartan argument. All matrix jets, positive-root denominators, flux factors, and cubic moments defining this finite coefficient depend smoothly on $(R,C)$ on the compact set, since $a,b,\nu_E,\kappa$ stay bounded away from zero. Therefore there is a finite $M_E$ such that

$$
\|\mathsf K_E(R,C)-\mathsf K_E(R_0,0)\|
\le M_E\bigl(|R-R_0|+|C|\bigr).
\tag{18}
$$

For instance $M_E$ may be taken as the supremum of the two first derivative norms in the common unitary fiber trivialization. It follows without freezing the scalar dynamics that

$$
\|g_\epsilon\mathsf K_E\|_{L^2(\mathrm{HS})}
\ge m_0-2M_E\epsilon.
\tag{19}
$$

The Hilbert--Schmidt normalization by $714^{-1/2}$ is already included: summing the $714$ source columns changes the scalar Gram in (17) into $m_0^2$, not $m_0^2/714$.

## Remainder conversion

The uniform matched contact expansion proved in [the retained passage estimate](stationary-contact-retained-passage.md#result), in the original physical source convention, is

$$
\mathscr O_{E,h}a_{E,\epsilon}
=h^{4/3}\mathcal V_{E,h}
\bigl[g_\epsilon\mathsf K_E\bigr]+r_{E,\epsilon,h},
\qquad
\|r_{E,\epsilon,h}\|\le C_{E,\epsilon}h^{11/8},
\tag{20}
$$

where $\mathcal V_{E,h}$ is the outgoing scalar/flux identification, isometric to the stated precision. Equation (20) is a passage estimate, not a consequence of smoothness alone. The family estimates above allow its constant to be uniform in $h$ and specify exactly how shape support enters it.

Using (20), choose fixed

$$
0<\epsilon\le\min\{\epsilon_0,m_0/(8M_E)\},
\tag{21}
$$

with the second bound omitted when $M_E=0$. Then, whenever $C_{E,\epsilon}h^{1/24}\le m_0/4$,

$$
\boxed{
\|\mathscr O_{E,h}a_{E,\epsilon}\|
\ge\frac{m_0}{2}h^{4/3},\qquad
\|\mathscr O_{E,h}a_{E,\epsilon}\|^2
\ge\frac{m_0^2}{4}h^{8/3}.
}
\tag{22}
$$

More precisely, (20) gives the variable-coefficient law

$$
\|\mathscr O_{E,h}a_{E,\epsilon}\|^2
=h^{8/3}\int|g_\epsilon|^2
\|\mathsf K_E(R,C)\|_{\mathrm{HS}}^2\,dR\,dC
+O_{E,\epsilon}(h^{65/24}).
\tag{23}
$$

An $O(\epsilon)$ discrepancy is a controlled fraction of the leading coefficient in (19), not an unweighted $O(\epsilon)$ passage error.

The role of the scalar phase in proving (20) is quantitative. From (14), an unweighted cubic-phase substitution costs $O(\rho^5/h)=O(h^{9/16})$, far larger than the required remainder. It cannot be made at the propagator level. After the matched amplitude has its dark linear term removed and its quadratic term treated with the endpoint boundary term, the selected cubic and angular pieces give the absolute phase-error bounds

$$
\frac1h\int_{-\rho}^{\rho}|t|^3|t|^5\,dt
=O(\rho^9/h)=O(h^{29/16}),\qquad
h\int_{-\rho}^{\rho}\frac{|t|^5}{h}\,dt
=O(\rho^6)=O(h^{15/8}).
\tag{24}
$$

Even a retained quadratic amplitude has phase-substitution error $O(\rho^8/h)=O(h^{3/2})$. Its leading cubic moment is an endpoint term and must still be matched rather than bounded absolutely. The cancellation is uniform in the shape parameter at the matrix Born level. If the transported dark column is $q(t)J=a_2t^2+a_3t^3+O(t^4)$, then (14) gives

$$
\frac{q(t)J}{\delta(t)}
=\frac{a_2}{\kappa}+\frac{a_3}{\kappa}t+O(t^2).
\tag{25}
$$

Writing $\phi'=\delta$, integration by parts yields

$$
-i\int e^{i\phi/h}qJ\,dt
=-h\left[e^{i\phi/h}\frac{qJ}{\delta}\right]_{-\rho}^{\rho}
+h\int e^{i\phi/h}\partial_t\left(\frac{qJ}{\delta}\right)dt.
\tag{26}
$$

The full inverse-gap endpoint identification cancels the displayed boundary term. The constant $a_2/\kappa$ has zero derivative, while the $O(t)$ remainder in the differentiated quotient costs $O(h\rho^2)=O(h^{13/8})$. Thus an off-center Cartan-axis contribution to $a_2$ need not vanish to avoid a lower-order contact term. The endpoint must use the same transported source and target frames as (26). Extending this calculation to the complete tangential operator remains part of (20). The exact shape variation of the cubic amplitude belongs to $\mathsf K_E$; it is not discarded by (24).

The compatible focus radius is $r_*=h^{3/5}$. Retain the frozen diagonal internal transport when comparing the regular finite-angular solution with its outer expression. The scalar matching error $r_*^3/h$ and the next angular matching error $h^2/r_*^2$ are both $h^{4/5}$. Their product with the first-edge bound $\rho^2$ is $h^{57/40}$. Inside the focus, the selected angular contribution costs $hr_*=h^{8/5}$, a retained quadratic amplitude costs $r_*^3=h^{9/5}$, and the scalar comparison error times the inner first-edge bound is $r_*^5/h=h^2$. A crude unselected inner bound $r_*^2=h^{6/5}$ would be insufficient; the dark source and retained internal factor matter.

The other compatible remainder scales are endpoint matching $h^2\rho^{-2}=h^{11/8}$, outer angular error $h\rho^2+h^2|\log h|$, fourth-order amplitude Taylor error $\rho^5=h^{25/16}$, and the selected phase errors (24). The endpoint exponent $11/8$ is the smallest of these exponents. The [retained passage proof](stationary-contact-retained-passage.md#matched-first-action) establishes the complete amplitude structure and these estimates. Independently, [the exact local Schur correction](local-stationary-schur-correction.md#result) changes the full physical Cauchy pair by $O(h^{3/2})$, so (20)--(23) persist for the corrected local stationary family. Its incoming pair is allowed this smaller perturbation. An exactly unchanged incoming pair and a global outgoing exterior identification remain separate problems.
