# Actual radial crossing packet

Date: 2026-10-14. Status: a normalized prepared-packet extension of the radial crossing law to the actual local BFSS effective operator and its second-order physical reconstruction, for the explicitly squeezed equal-spacing family below. The new estimate retains the scalar annihilator before comparing propagators. It handles the principal quartic term, the actual Cartesian shape dependence, and the contact connection. It does not give the coefficient for a general width-$\sqrt h$ tangential envelope or a normalized full Spin(9) projection. The unit [ENTRY](../ENTRY.md) was reread in full. This deduction awaits independent review.

## Result

Fix a regular SU(3) collinear contact with short spacings $a=b=a_0>0$, a long axis $e$, and the full decorated quadratic occupation cluster $P\oplus T\oplus D$. Keep both triangle orientations and the complete Cartan Clifford module. Use the same invariant coefficient $C$ and normalized normal shell $F_h$ as in [angular radial crossing dynamics](angular-radial-crossing-dynamics.md), with normal momentum radius $\nu>0$. Set

$$
\chi=\frac32,\qquad \alpha=\frac{3}{2a_0},\qquad
\kappa=\alpha\nu^2,\qquad b_Y^2=\frac{24}{a_0^4},\qquad
c_1=3^{1/6}\Gamma(2/3),\qquad \rho=h^{5/16}.
\tag{1}
$$

There are ten Cartesian directions tangent to the collinear stratum. Prepare a normalized Gaussian $g_\sigma$ in these directions, with position width $\sigma=h^{2/3}$ and zero mean tangential momentum. Its momentum width is $h/\sigma=h^{1/3}$. In the smooth contact frame specified below, the normalized contact coefficient is

$$
\Psi_h(s,q)=g_\sigma(s)F_h(q),\qquad
g_\sigma(s)=(\pi\sigma^2)^{-5/2}e^{-|s|^2/(2\sigma^2)},
\qquad s\in\mathbb R^{10},\quad q\in e^\perp\simeq\mathbb R^8.
\tag{2}
$$

Fixed smooth invariant cutoffs and exact normalization alter the formulas below by arbitrarily high powers of $h$. The physical section includes the actual moving fiber frame; (2) is its coefficient, not a constant laboratory polarization. It is exactly invariant under the Spin(8) subgroup fixing $e$.

Let $H_h^{\rm loc}$ be the actual local resonant effective operator, with its full scalar principal potentials, within-block connection and Yukawa terms, and graph-bounded second-order coefficient. Uniformly gapped occupations are eliminated with their endpoint identification retained; the extra simple occupations at this symmetric contact are retained before using their established order-$h$ support separation. Let $D_h$ be the exact block-diagonal reference for $H_h^{\rm loc}$. The endpoint unitary uses the actual gap and the actual order-$h$ interblock vertex:

$$
\begin{aligned}
(S_\rho)_{jT}(x)&=-\vartheta_\rho(x)
\frac{C_{jT}(x)}{\lambda_j(x)-\lambda_T(x)},\\
(S_\rho)_{Tj}&=-(S_\rho)_{jT}^*,\\
T_\rho&=e^{hS_\rho},\\
\mathscr S_h^d&=D_h(0,\rho)T_\rho^*U_h(\rho,-\rho)T_\rho D_h(-\rho,0).
\end{aligned}
\tag{3}
$$

Here $j=P,D$, all other entries of $S_\rho$ are zero, and $\vartheta_\rho$ is supported on the normal endpoint annulus. It is never used at the focus. The gap on this support is bounded below in absolute value by $c\rho^2$.

Then

$$
\boxed{
P_D\mathscr S_h^d\Psi_h
=i\sqrt\chi\,c_1\kappa^{-2/3}h^{2/3}
g_\sigma L_{D,q}Y_TF_h+O_{L^2}(h^{19/16}).
}
\tag{4}
$$

In particular,

$$
\boxed{
\|P_D\mathscr S_h^d\Psi_h\|^2
=\frac{18}{a_0^4}\,3^{1/3}\Gamma(2/3)^2
\left(\frac{3\nu^2}{2a_0}\right)^{-4/3}h^{7/3}
+O(h^{113/48}).
}
\tag{5}
$$

The effective-to-physical interpretation of (4) keeps the exact second-order dressed and energy-filtered reconstruction at both endpoints. Its $O(h^2)$ full-state error is smaller than the remainder in (4). Thus (5) is an actual prepared BFSS passage law for the reconstructed $D$ channel, rather than a bare-occupation claim after discarding the $O(h)$ physical dressing. The precise preparation is given below.

## Cartesian shape

Use mass-normalized Jacobi vectors $X,Y\in\mathbb R^9$ defined so that the long separation is $\sqrt2X$ and the short separations are $X/\sqrt2\pm\sqrt{3/2}Y$. At the contact,

$$
X=R_0e,\qquad Y=0,\qquad R_0=\sqrt2a_0.
$$

Write

$$
X=R_0e+\zeta,\qquad Y=\eta e+q,\qquad
s=(\zeta,\eta),\qquad q\perp e.
\tag{6}
$$

The slow Cartesian kinetic energy is exactly $-(h^2/2)(\Delta_s+\Delta_q)$. The three principal potentials are

$$
\begin{aligned}
V_P&=2\sqrt2|X|,\\
V_T&=V_P+\delta(X,Y),\\
V_D&=V_P+2\delta(X,Y),\\
\delta(X,Y)&=
\left|\frac X{\sqrt2}+\sqrt{\frac32}Y\right|
+\left|\frac X{\sqrt2}-\sqrt{\frac32}Y\right|-\sqrt2|X|.
\end{aligned}
\tag{7}
$$

These formulas retain the actual shape and its force. At $s=0$, $\delta=2\sqrt{a_0^2+(3/2)|q|^2}-2a_0$, hence

$$
\delta(0,q)=\alpha|q|^2-\frac{9}{16a_0^3}|q|^4+O(|q|^6).
\tag{8}
$$

There is no quotient-metric approximation in (7). Transforming it to body shape variables gives the metric, mechanical connection and compensated angular kinetic form of [fixed-type shape crossing](fixed-type-shape-crossing.md). The singular radial centrifugal term is already part of the exact Cartesian normal kinetic operator on $F_h$; it is not estimated as a small potential. Working in (6) is possible because only the fixed-axis stabilizer is imposed here.

Let $\overline\delta(s,r)$ be the spherical average of $\delta(s,r\omega)$ in the $q$ variable, with $r=|q|$, and set $R_{\rm an}=\delta-\overline\delta$. Smooth Taylor expansion of (7) gives, with the corresponding finite differentiated bounds,

$$
\begin{aligned}
\overline\delta(s,r)-\alpha r^2
&=O(|s|r^2+r^4+|s|^4),\\
R_{\rm an}(s,q)&=O(|s|^2r+|s|^2r^2),\\
\nabla_q\delta(s,q)-v(s,r)q
&=O(|s|^2(1+r)),
\qquad v(s,r)=r^{-1}\partial_r\overline\delta(s,r).
\end{aligned}
\tag{9}
$$

The $|s|^4$ term is $q$ independent and may be placed in the common tangential reference separately for each block; retaining it as a remainder also satisfies the bounds below. To see why the nonradial term begins quadratically in the tangential deviation, the sum of the two short lengths depends on $|X|^2$, $|Y|^2$ and $(X\cdot Y)^2$. Its first angularly nonconstant terms are proportional to $\eta(\zeta_\perp\cdot q)$ and $(\zeta_\perp\cdot q)^2$. There is no term with one tangential deviation and a nonradial quadratic form in $q$. The symmetric contact is used at this point.

## Frame and coefficient

Use a smooth Spin(8)-equivariant local fiber trivialization obtained from the endpoint axis $X/|X|$ and contact-parallel root frames. The initial section includes this exact trivialization. Along root-direction variation the boson and eigenspinor frames can be chosen with

$$
e_i'=-n(n'\cdot e_i),\qquad
U'=\tfrac12\gamma(n')\gamma(n)U.
\tag{10}
$$

Their occupation-preserving Berry compression vanishes at contact. The other rootwise frame derivatives change one root occupation by $\pm2$; their energy change is $\pm2r_{\rm root}\ne0$, so they lie outside the same-energy resonant block. The physical Cartan–Cartan shape tensor vanishes because the fixed-diagonal Cartan slice is affine. These are the actual coefficient facts established in [the subprincipal form](regular-band-subprincipal.md) and [the noncollinear coefficient](short-sector-higher-coupling.md#noncollinear-coefficient). They imply that the contact diagonal generator for every normal carrier is the complete $Y_j$ of the radial calculation. A tangential frame connection may multiply the small tangential momentum and is retained in the estimate below.

The three-root interoccupation coefficient is independent of slow momentum. Rootwise Berry, shape and orbital–slow terms cannot make this three-root occupation change. The actual splitting coefficient is odd under transverse inversion in the compatible root frame, as in [the spatial jet calculation](second-order-dark-wavepacket.md). Thus there is no pure normal quadratic vertex. In the Cartesian coordinates (6), smooth covariance and the change from the laboratory normal to the endpoint-axis normal give

$$
\begin{aligned}
C_{jT}(s,q)&=\sqrt\chi L_{j,q}+R_{C,j}(s,q),\\
R_{C,j}&=O(|s|\,|q|+|q|^3+|s|^2),\\
B_j(s,q,p_s,p_q)&=Y_j+R_{B,j},\\
R_{B,j}&=O(|s|+|q|+|p_s|)
\end{aligned}
\tag{11}
$$

on the fixed normal momentum annulus, as localized semiclassical matrix symbols with bounded derivatives. The $|s|^2$ term permits the fact that $Y=\eta e$ is not exactly parallel to $X$ when $\zeta_\perp\ne0$. The normal contact connection has no omitted $O(1)$ term proportional to $p_q$. Smooth $h^2$ ordering, Born–Huang, gauge, off-energy and virtual-complement terms are kept in $H_h^{\rm loc}$; their localized graph bound costs $O(h\rho)$ in this passage.

## Normalized moment

Set

$$
m(t)=\sqrt h+|t|,\qquad
E(t)=\sigma+|t|\frac h\sigma+t^2,\qquad
\pi_h=\frac h\sigma.
\tag{12}
$$

On $|t|\le\rho$, normalized ordered moments of the scalar and diagonal evolutions satisfy

$$
\|s^\mu q^\gamma p_q^\beta u(t)\|
\le C_{\mu\gamma\beta} E(t)^{|\mu|}m(t)^{|\gamma|},
\qquad
\|p_su(t)\|\le C(\pi_h+|t|).
\tag{13}
$$

Centered higher tangential momentum words obey the analogous bound. The initial estimates use the exact normalized momentum-shell representation of $F_h$ and the squeezed Gaussian; no fixed-carrier Schwartz assertion is made. Their propagation follows by commuting ordered Cartesian position and momentum words through (7). The normal force is linear in $q$ plus smooth higher terms, the tangential force is bounded, and all derivatives are bounded on the regular chart. The $h$ factors produced by commutation are dominated by the corresponding position–momentum scales because $\sigma\pi_h=h$. The same finite weighted estimates apply after the polynomial and matrix insertions below by the inhomogeneous commutator argument.

At the chosen exponents,

$$
E(\rho)=O(\rho^2),\qquad
m(\rho)=O(\rho),\qquad \pi_h=O(\rho).
\tag{14}
$$

Arbitrarily many such moments control fixed chart and momentum cutoffs. Endpoint annular localization follows from $q(t)=q+tp_q+O(t^2q+t^3p_q)$ with the coefficient perturbations controlled by (13): $|q|/(\nu\rho)=1+o(1)$ at $t=\pm\rho$ in all required weighted norms. The initial radial shell width and tangential squeezing both remain included in this statement.

## Annihilator estimate

Put $A=L_{D,q}$ and $B=L_{D,p_q}$, with the contact matrices. The same estimates hold for the $P$ block. Initially

$$
A\Psi_h=B\Psi_h=0.
\tag{15}
$$

Let $G_j(t)$ be the exact scalar propagator of (7). For a scalar Hamiltonian with potential radial in $q$, possibly depending on all tangential variables, the subspace $\{J_qf(s,|q|)\}$ is invariant. Consequently both initial annihilators persist exactly for its scalar evolution.

For the actual nonradial scalar potential, set $a(t)=AG_T(t)\Psi_h$ and $b(t)=BG_T(t)\Psi_h$. Their commutator equations are

$$
\begin{aligned}
\partial_t a&=-\frac ih H_T^{\rm sc}a+b,\\
\partial_t b&=-\frac ih H_T^{\rm sc}b-v(s,r)a
-L_D\bigl(\nabla_q\delta-v(s,r)q\bigr)G_T(t)\Psi_h.
\end{aligned}
\tag{16}
$$

Here $L_D(w)=\sum_iL_{D,i}w_i$, and $v$ is a bounded scalar multiplier. Duhamel and Gronwall, using (9) and (13), give

$$
\boxed{
\|BG_T(t)\Psi_h\|\le C|t|E(t)^2,
\qquad
\|AG_T(t)\Psi_h\|\le Ct^2E(t)^2.
}
\tag{17}
$$

There is no $h^{-1}$ loss in this annihilator estimate. In particular the scalar part of the actual first Born output is $O(\rho^3E(\rho)^2)=O(\rho^7)$, rather than an uncontrolled projection of a full-state propagation error. Equation (17) is also the point where the actual axis/shape fluctuation enters the proof.

## Relative propagation

For the coefficient extraction compare $G_j$ with the exact product reference $G_j^0$ generated by

$$
H_j^0=-\frac{h^2}{2}\Delta_s+2\sqrt2|R_0e+\zeta|
-\frac{h^2}{2}\Delta_q+j\alpha|q|^2,
\qquad j=0,1,2.
\tag{18}
$$

The tangential Hamiltonian is common to all blocks and cancels in the product interaction reference. Its acceleration is retained. The perturbing principal multiplier obeys the weighted estimate

$$
\|R_j u(t)\|
\le C\{E(t)m(t)^2+m(t)^4+E(t)^2m(t)+E(t)^4\}
\tag{19}
$$

on the inserted normalized families. A $q$ insertion gives one further $m(t)$ by weighted Duhamel. The constant matrix $Y_T$ commutes with both scalar propagators. After expanding the source internal rotation, (17) removes its zeroth term, so the surviving relative-propagator comparison has an additional $|t|$:

$$
\begin{aligned}
&\left\|t\left[G_D(t)^*AG_T(t)
-(G_D^0(t))^*AG_T^0(t)\right]Y_T\Psi_h\right\|\\
&\hspace{1cm}\le
\frac{Ct^2}{h}m(t)
\{E(t)m(t)^2+m(t)^4+E(t)^2m(t)+E(t)^4\}.
\end{aligned}
\tag{20}
$$

To prove (20), expand one scalar propagator difference at a time by Duhamel, place $R_j$ on the propagated weighted input, and commute the one output $q$ insertion through the remaining bounded-time scalar propagation. The moment propagation (13), including its inhomogeneous form, supplies the displayed additional $m(t)$. This proves an estimate for the vertex-weighted relative operator, rather than applying the vertex to an unweighted state error. No normalization factor is introduced after this step.

Integrating (20) and using (14) gives

$$
O\left(
\frac{\rho^6E(\rho)+\rho^8+\rho^5E(\rho)^2+\rho^4E(\rho)^4}{h}
\right)=O(\rho^8/h)=O(h^{3/2}).
\tag{21}
$$

Terms containing $\sqrt h$ in place of $\rho$ are smaller. This explicitly treats the principal quartic correction whose bare full-state Duhamel estimate would be too large.

The other actual coefficient changes have the following integrated bounds:

$$
\begin{aligned}
\int_{-\rho}^{\rho}\|R_Cu(t)\|dt
&\le C\{\sigma\rho^2+\pi_h\rho^3+\rho^4+\rho E(\rho)^2\},\\
\text{within-block }R_B\text{ correction}
&\le C\{\pi_h\rho^3+\rho^4+\sqrt h\,\rho^3\},\\
h^2\text{ effective coefficient correction}
&\le Ch\rho.
\end{aligned}
\tag{22}
$$

For the second line, Duhamel for the diagonal internal evolution gives a defect $O(|t|(\pi_h+m(t)+E(t)))$ before the linear vertex acts. Its weighted $q$ norm has the additional $m(t)$, yielding (22). The target internal defect acts on the same first-action family. Thus every connection term specified in (11) is included. The first two bounds are $O(h^{5/4})$.

The order-$h$ interblock graph remains the star $P\leftrightarrow T\leftrightarrow D$. Its second Dyson contribution from $T$ to $D$ vanishes. The first action has the internal gain $O(|t|m(t))$, together with the smaller terms (17), (22). With fixed local vertex cutoffs, third and higher Dyson contributions are $O(\rho^5+\sqrt h\,\rho^4)$; inserted coefficient remainders obey the same or smaller bounds. Extra order-$h^2$ edges are already covered by $h\rho$. This compares the full local propagator, not only its first Born term.

## Endpoint comparison

The actual inverse-gap endpoint in (3) must be compared with the radial one before using the frozen theorem. On the endpoint annulus, (9), (11), (13) imply

$$
\|S_\rho-S_\rho^0\|_{\rm packet}
\le C\left(\frac{E(\rho)}\rho+\rho+
\frac{E(\rho)^2}{\rho^2}\right)=O(\rho).
\tag{23}
$$

Here the notation denotes the finite weighted packet estimates, not a uniform operator bound on the whole chart. Actual and reference inverse gaps are smooth on that annulus. Their multiplier difference gives $O(h\rho)$ in the endpoint amplitude. Comparing the scalar references in the linear endpoint correction uses the same darkness as (20): the internally rotated source has an additional $\rho$, and the scalar nonradial contribution is bounded by (17). The result is $O(\rho^5+h\rho)$.

Both endpoint generators have operator norm $O(\rho^{-1})$ with their annular cutoff. The exponential remainder can therefore be bounded by $O(h^2/\rho^2)$ without relying on any unnormalized small-projection estimate. Evolution of the added endpoint component costs $O(h\rho)$ after the leading boundary cancellation. Consequently

$$
\boxed{
\|P_D(\mathscr S_h^d-\mathscr S_h^{0,d})\Psi_h\|
\le C\left(\rho^4+\frac{\rho^8}{h}
+h\rho+\frac{h^2}{\rho^2}\right)
=O(h^{5/4}).
}
\tag{24}
$$

The product reference in (18) has precisely the normalized radial passage law already proved in [angular radial crossing dynamics](angular-radial-crossing-dynamics.md); the common exact tangential propagation cancels. Its error is $O(h^{19/16})$, larger than (24). Combining the two proves (4). The normal identity $\|L_{D,q}Y_TF_h\|^2=b_Y^2(h/2+O(h^2))$ proves (5).

## Physical preparation

Let $\mathcal J_2$ be the exact second-order energy-filtered reconstruction of [second-order band dressing](second-order-band-dressing.md), together with the retained local off-resonant endpoint identification. Choose its fixed energy window to contain the packet energy with a fixed margin. All involved Cartesian semiclassical momentum words are uniformly bounded by (13). Powers of the local differential generator minus the contact energy give arbitrarily high fixed-order localization for its packet. The bounded exact virtual correction is $O(h^2)$, so a fixed smooth functional-calculus comparison gives an $O(h^2)$ filter change for the complete effective seed; no arbitrary-order locality of that exact correction is assumed. Retain the filters themselves in the physical preparation. There is no replacement of a physically dressed state by a bare oscillator embedding.

The physical input is the normalized reconstructed version of the following coefficient, with a further fixed energy cutoff supported where the reconstruction's retained filter equals one:

$$
f_{{\rm in},h}=T_\rho D_h(-\rho,0)\Psi_h.
\tag{25}
$$

Prepare the output reference with the same reconstruction applied to $T_\rho D_h(\rho,0)$ and the contact coefficients in (4). More intrinsically, pull the evolved physical state back through this prepared output identification and then apply $P_D$. The reconstruction is isometric on the fixed filtered window up to $O(h^4)$ in its Gram operator, and its full-space propagation error is $O(h^2)$ on this shrinking interval. These errors preserve both (4) and (5). The fixed-cutoff interior collar condition holds for all sufficiently small $h$ by (13). Physical Weyl and gauge reconstruction is the same equivariant one used in the earlier regular-band results.

Thus the theorem concerns the measured reconstructed channel associated with the specified incoming and outgoing preparation. Discarding an order-$h$ endpoint dressing or changing to an arbitrary bare incoming polarization would be a larger error than the amplitude being measured.

## Tangential limitation

The squeezing is substantive. In the actual aspect angle $\theta=\arctan\sqrt{b/a}$, put $F_{\pm,u}=K_{\pm,u}/\sqrt\lambda$. The established active-frame derivative gives

$$
\begin{aligned}
L_{D,u}\partial_\theta J_u
&=\sqrt{\lambda/2}
\left[-G_+F_{+,u}\widehat\otimes F_{-,u}
+F_{+,u}\widehat\otimes G_-F_{-,u}\right]C,\\
\|L_{D,u}\partial_\theta J_u\|^2&=2\lambda.
\end{aligned}
\tag{26}
$$

The two terms are orthogonal because $F_v^*GF_u=0$, and each normal derivative has squared norm two. Differentiating $L_{D,u}J_u=0$ shows that a frozen contact polarization at a fluctuating aspect has the nonzero defect $-(L_{D,u}\partial_\theta J_u)\delta\theta$. A width-$\sqrt h$ aspect fluctuation therefore has a candidate $h^{7/6}$ cubic-passage contribution, at the same order as (4). Formula (4) is not claimed for that family. A full coefficient there must also specify the tangential momentum envelope and the physical source convention.

More generally, $\sigma=h^a$ suppresses the direct tangential coefficient error by the elementary norm estimate used here when

$$
\frac{13}{24}<a<\frac{37}{48},
\tag{27}
$$

since $\sigma\rho^2$, $(h/\sigma)\rho^3$, and $\rho^4$ must all be $o(h^{7/6})$. The stated theorem uses $a=2/3$, for which (14) also makes the principal comparison particularly transparent. Equation (27) alone is not offered as a complete extension of every bound to the entire interval.

Full Spin(9) projection remains separate. The [full angular projection calculation](full-angular-projected-packet.md) has a normalization cost $h^{-15/4}$ for its different generic coherent seed, and does not authorize dividing (4) by a projection norm. The present squeezed seed has not had its full-group normalization or fixed-type propagation computed. No radiation injection, stationary-state coverage, or positive point-spectrum conclusion follows from this local double-short-pair passage.

The subsequent [fixed-type calculation](fixed-type-crossing-packet.md) constructs a different, directly normalized $(6,6,6,0)$ multiplicity packet with odd aspect parity. It retains the exact compensated angular operator and obtains the same positive double-short passage coefficient. It does not derive that result by dividing the present remainder by a full-group projection norm.
