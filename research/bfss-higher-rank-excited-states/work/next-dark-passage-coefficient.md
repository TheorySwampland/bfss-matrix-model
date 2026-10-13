# Next dark passage coefficient

Date: 2026-10-14. Status: a finite-dimensional next-contact theorem with a source-covariant coefficient, followed by an exact reduction of the still uncomputed equal-spacing BFSS matrix. The amplitude scale is $h^{5/3}$ with a controlled $O(h^{7/4})$ remainder. This does not decide whether the actual BFSS coefficient vanishes and is not a packet, scattering, or point-spectrum conclusion. The deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was reread in full.

## Result

The [complete contact cancellation](complete-dark-contact-coefficient.md) and its [generic extension](generic-dark-contact-coefficient.md) remove the endpoint-renormalized order-$h^{4/3}$ long-pair scalar-ray coefficient on the specified decorated dark source. The next coefficient is not the derivative of an isolated second-order Hamiltonian entry. It must be computed after exact first-order dark-column dressing and with the physical source inclusion retained.

In the finite-dimensional notation below, let $J$ be the leading source inclusion and write its first correction as $J+h\eta$. After the divided dressing, write the generator as $\Lambda+hA+h^2E+O(h^3)$, where $A(t)J=0$ exactly. For an observed target $j$ with $E_{jk}(0)J=0$, define

$$
\boxed{
\mathscr D_j=\frac d{dt}\bigl(E_{jk}(t)J+A_{jk}(t)\eta\bigr)\Big|_{t=0}.
}
\tag{1}
$$

For a quadratic gap $\lambda_j-\lambda_k=\kappa_jt^2+O(t^3)$ and the window $\rho=h^{1/4}$, the dressed target amplitude is

$$
\boxed{
h^{5/3}c_1\operatorname{sgn}(\kappa_j)|\kappa_j|^{-2/3}\mathscr D_j
+O(h^{7/4}),
\qquad c_1=3^{1/6}\Gamma(2/3).
}
\tag{2}
$$

The source correction in (1) is necessary even when the selected canonical preparation has $\eta=0$. An order-$h$ source-block rotation mixing the leading dark image with its bright complement changes $\dot E_{jk}(0)J$. It also changes $\eta$, and the two changes cancel in (1).

## Finite evolution

Consider a smooth finite-dimensional Hermitian evolution on a fixed interval about zero,

$$
ih\dot v=H_h^{\mathrm d}(t)v,
\qquad
H_h^{\mathrm d}=\Lambda(t)+hA(t)+h^2E(t)+h^3R_h(t),
\qquad
\Lambda=\bigoplus_\ell\lambda_\ell I_\ell.
\tag{3}
$$

The coefficients and the finitely many derivatives used below are uniformly bounded. Fix a source block $k$, an isometry $J:\mathcal D\to\mathcal E_k$, and a bounded source correction $\eta:\mathcal D\to\mathcal E_k$. Assume

$$
A(0)=0,\qquad A(t)J=0\quad\text{for every nearby }t.
\tag{4}
$$

For the observed target $j\ne k$, require

$$
\delta_j(t)=\lambda_j(t)-\lambda_k(t)=\kappa_jt^2+O(t^3),
\qquad \kappa_j\ne0,
\qquad E_{jk}(0)J=0.
\tag{5}
$$

There is no requirement that $E_{kk}(0)$ preserve $\operatorname{Ran}J$, or that every other outgoing $E_{\ell k}(0)J$ vanish. Let $D_\Lambda(t,s)$ be the exact principal phase propagator and $U_h^{\mathrm d}(t,s)$ the propagator of (3). Prepare

$$
v(-\rho)=D_\Lambda(-\rho,0)(J+h\eta)c,
\qquad c\in\mathcal D.
\tag{6}
$$

An $O(h^2)$ correction to this preparation does not change (2). If desired, $J^*\eta+\eta^*J=0$ makes it normalized to first order. Equations (2) and (6) mean the operator-norm statement

$$
\begin{aligned}
&P_jD_\Lambda(0,\rho)U_h^{\mathrm d}(\rho,-\rho)
D_\Lambda(-\rho,0)(J+h\eta)c\\
&\quad=h^{5/3}c_1\operatorname{sgn}(\kappa_j)|\kappa_j|^{-2/3}
\mathscr D_jc+O(h^{7/4})\|c\|.
\end{aligned}
\tag{7}
$$

A smooth source correction $\eta(t)$ evaluated at $-\rho$ has the same coefficient with $\eta(0)$: replacing it by that value costs $O(h\rho^3)$ in the first target action, and the remaining evolution error obeys the same bound.

## Remainder

Pass to the principal interaction frame. Its interaction generator is $K_h=A^{\mathrm I}+hE^{\mathrm I}+O(h^2)$. Equations (4) imply

$$
\|K_h(t)\|\le C(|t|+h),
\qquad
\|K_h(t)(J+h\eta)\|\le Ch.
\tag{8}
$$

Thus all terms after the first Duhamel action, estimated collectively using the full unitary propagator on the left, are

$$
O\!\left(h\rho(\rho^2+h\rho)\right)
=O(h\rho^3+h^2\rho^2).
\tag{9}
$$

In particular, an order-$h$ first action of $E_{kk}(0)$ can rotate the source into a bright direction, but its later action by $A$ already lies in (9). Discarding this process is unnecessary. The $h^3R_h$ Hamiltonian remainder contributes $O(h^2\rho)$. The global condition $A(0)=0$, inherited from the collinear common-contact setup, is used in (8); the weaker condition $A(t)J=0$ alone would not justify (9).

The first outgoing action, up to $O(h^2\rho)$, is

$$
-ih\int_{-\rho}^{\rho}e^{i\Phi_j(t)/h}b_j(t)\,dt,
\quad
\Phi_j(t)=\int_0^t\delta_j(s)\,ds,
\quad b_j=E_{jk}J+A_{jk}\eta.
\tag{10}
$$

Here $b_j(0)=0$ and $\dot b_j(0)=\mathscr D_j$. Use the smooth real cubic coordinate

$$
\tau=\left(\frac{3\Phi_j(t)}{\kappa_j}\right)^{1/3}
=t+O(t^2).
\tag{11}
$$

Its transformed amplitude and endpoints satisfy

$$
b_j(t(\tau))\frac{dt}{d\tau}
=\mathscr D_j\tau+O(\tau^2),
\qquad \tau_\pm=\pm\rho+O(\rho^2).
\tag{12}
$$

This exact phase change avoids an uncontrolled estimate of the quartic phase term. The oscillatory full-line moment is

$$
\int_{\mathbb R}\tau e^{i\kappa_j\tau^3/(3h)}\,d\tau
=ic_1\operatorname{sgn}(\kappa_j)|\kappa_j|^{-2/3}h^{2/3}.
\tag{13}
$$

The moment can be defined by Abel regularization or by its convergent separate oscillatory tails. It follows by substituting $u=|\kappa_j|\tau^3/(3h)$ on the positive half-line and using $2\sin(\pi/3)=\sqrt3$.

The amplitude remainder in (12) costs $O(h\rho^3)$ without exploiting oscillation. Integration by parts bounds the two linear-amplitude tails by $O(h^2/\rho)$ after the outer factor $h$. Combining these with (9) gives

$$
O(h\rho^3+h^2/\rho+h^2\rho+h^2\rho^2).
\tag{14}
$$

At $\rho=h^{1/4}$ the first two powers are both $h^{7/4}$, proving (7). For a unit coefficient $c$ with $\mathscr D_jc\ne0$, its target probability is consequently

$$
c_1^2|\kappa_j|^{-4/3}h^{10/3}\|\mathscr D_jc\|^2
+O(h^{41/12}).
\tag{15}
$$

## Endpoint

The sharp interval has a smaller endpoint term even after the first divided dressing. One additional integration by parts in (12) gives the first-Born refinement

$$
\begin{aligned}
-ih\int_{-\rho}^{\rho}e^{i\Phi_j/h}b_j\,dt
={}&h^{5/3}c_1\operatorname{sgn}(\kappa_j)|\kappa_j|^{-2/3}\mathscr D_j\\
&-h^2\left[e^{i\Phi_j(t)/h}\frac{b_j(t)}{\delta_j(t)}\right]_{-\rho}^{\rho}
+O(h^3\rho^{-4}+h^2\rho).
\end{aligned}
\tag{16}
$$

The displayed quotient is evaluated only at the nonzero endpoints. It is generally singular like $1/t$ at the contact and is not proposed as another smooth dressing. At $\rho=h^{1/4}$ this endpoint term is $O(h^{7/4})$, and the residual in (16) is $O(h^2)$. The full evolution still has the multiple-action remainder (9), so (16) alone does not improve (7).

There are also the larger endpoints already required in [renormalized dark passage](renormalized-dark-passage.md). Before the divided dressing, write the internal-frame generator as $\Lambda+hC+h^2B+O(h^3)$ with $C_{kk}=0$. If each dark column $C_{\ell k}J$ is divisible by the corresponding outgoing gap, define

$$
F_\ell(t)=\frac{C_{\ell k}(t)J}{\lambda_\ell(t)-\lambda_k(t)},
\qquad S_{\ell k}J=-F_\ell,
\qquad S^*=-S,
\qquad T_h=e^{hS}.
\tag{17}
$$

The extension of $S_{\ell k}$ is zero on the source complement, and its other independent blocks are zero. Then

$$
\begin{aligned}
A&=C+[\Lambda,S],\\
E&=B+[C,S]+\tfrac12[[\Lambda,S],S]-i\dot S,
\end{aligned}
\tag{18}
$$

and $A(t)J=0$. At the common contact $C(0)=0$ and $\Lambda(0)$ is scalar on these blocks, so $A(0)=0$. The actual preparation corresponding to (6) is

$$
u(-\rho)=T_h(-\rho)D_\Lambda(-\rho,0)(J+h\eta)c,
\tag{19}
$$

and the target extraction includes $T_h(\rho)^*$. If the exact within-block order-$h$ transport had first been removed by $U(t)$, its factors must also be restored: the preparation is $U(-\rho)T_h(-\rho)D_\Lambda(-\rho,0)(J+h\eta)c$, and extraction contains $T_h(\rho)^*U(\rho)^*$.

These factors specify the observable. Omitting them restores the bare term $-h[e^{i\Phi_j/h}F_j]_{-\rho}^{\rho}$ and changes the physical preparation and measurement. It is larger than (2) in general. This remains true when the long-pair $F_j(0)=0$: an $O(ht)$ endpoint at this window has size $h^{5/4}$.

## Source covariance

Make a smooth order-$h$ block-diagonal frame change $v=e^{hR(t)}w$, with $R^*=-R$ and $[\Lambda,R]=0$. Equation (18), now applied to $R$, gives

$$
A\longmapsto A,
\qquad
E_{jk}\longmapsto E_{jk}+A_{jk}R_{kk}-R_{jj}A_{jk}
\quad(j\ne k).
\tag{20}
$$

The derivative term $-i\dot R$ is block diagonal. Put $L_j=\dot A_{jk}(0)$. Since $A(t)J=0$, also $L_jJ=0$, and hence

$$
\dot E_{jk}(0)J\longmapsto
\dot E_{jk}(0)J+L_jR_{kk}(0)J.
\tag{21}
$$

The same physical source becomes

$$
\eta\longmapsto\eta-R_{kk}(0)J.
\tag{22}
$$

Equations (21)–(22) prove the invariance of (1) under this remaining freedom. General frame changes also require transforming and matching the full endpoint construction (17)–(19); no bare derivative is assigned an invariant meaning independently of those maps.

A two-dimensional source already exposes the issue. Take $J=e_1$, $A_{jk}(t)=t(0,\ell)$, and $E_{jk}=0$. Initially $\eta=0$ and $\mathscr D_j=0$. A constant anti-Hermitian source rotation with $R_{kk}e_1=e_2$ gives $\dot E_{jk}(0)J=\ell$ in the new frame. Its physical source correction is $\eta=-e_2$, so the added $L_j\eta=-\ell$ cancels it. Reading the transformed Hamiltonian slope alone would falsely predict a nonzero passage.

## BFSS reduction

Return to the equal-spacing central ray of [the complete coefficient calculation](complete-dark-contact-coefficient.md): $c_1=-e$, $c_2=0$, $c_3=e$ at the event, with the trace-zero transverse velocity $(-\nu\eta/3,2\nu\eta/3,-\nu\eta/3)$ and the actual incoming principal Hamiltonian force. Let $J=J_\eta$ be its normalized decorated dark inclusion. Use the canonical fixed-$e$ frame and canonical off-resonant dressing before removing exact diagonal transport,

$$
i\dot U_P=G_PU_P,\qquad i\dot U_T=G_TU_T,
\qquad U_P(0)=U_T(0)=I.
\tag{23}
$$

Here $C(t)=(H_1)_{PT}(\gamma(t))$ and $B(t)=(H_2)_{PT}(\gamma(t))$ are the actual canonical symbols along that trajectory. Define

$$
q(t)=U_P(t)^*C(t)U_T(t),
\qquad
\widehat B(t)=U_P(t)^*B(t)U_T(t),
\qquad
F_P(t)=\frac{q(t)J}{\delta(t)}.
\tag{24}
$$

The principal gap is even on this symmetric trajectory, with $\delta(t)=\kappa t^2+O(t^4)$ and $\kappa=-\nu^2$. The known all-bend dark relation and first internal moment imply

$$
q(0)J=q'(0)J=q''(0)J=0,
\quad F_P(0)=0,
\quad F_P''(0)=\frac{q^{(4)}(0)J}{12\kappa}.
\tag{25}
$$

The main first-order graph joins $P$ to the triangle block $T$, and $T$ to the double-pair block. It has no $P$–double-pair edge and no residual diagonal edge after (23). Consequently the $PT$ block of both $[C^{\mathrm I},S]$ and $[[\Lambda,S],S]$ in (18) vanishes: two such graph edges cannot connect $T$ to $P$. The additional equal-spacing resonant occupations have no first-order edge to the main cluster by [the occupation support calculation](simple-crossing-wavepacket.md#occupation-support). Thus the selected main-cluster expression is

$$
E_{PT}(t)J=\widehat B(t)J+iF_P'(t).
\tag{26}
$$

The preceding complete contact theorem is precisely $E_{PT}(0)J=0$. For the canonical source choice $\eta=0$, the unresolved next coefficient reduces to

$$
\boxed{
D_P=\left(\dot B+iG_PB-iBG_T\right)(0)J
+\frac{i}{12\kappa}q^{(4)}(0)J.
}
\tag{27}
$$

For another physical source convention, add $\dot A_{PT}(0)\eta$ as required by (1). The dot on $B$ in (27) differentiates the full canonical second-order symbol along the actual phase-space trajectory, including the evolving slow momentum.

## Fourth jet

The symmetric ray has even axial coordinates and odd bend coordinate under time reversal combined with bend reflection. The canonical interoccupation vertex is odd in that bend, including its Bose/Fermi blocks. Consequently $C''(0)=C^{(4)}(0)=0$ as raw matrices along this ray. Put

$$
Y_P=G_P(0),\quad Y_T=G_T(0),\quad
G_1=\dot G_T(0),\quad G_2=\ddot G_T(0),\quad
L=C'(0),\quad C_3=C'''(0).
\tag{28}
$$

The actual [equal-spacing internal moment](factorized-crossing-channel.md#long-pair-moment) gives

$$
LY_T^nJ=0,\qquad n=0,1,2,3.
\tag{29}
$$

The last equality uses equal spacing; its generic-spacing analogue does not vanish. Direct differentiation of (24) then yields

$$
\boxed{
\begin{aligned}
q^{(4)}(0)J={}&
4iY_PC_3J-4iC_3Y_TJ
+12Y_PLG_1J\\
&-8LG_1Y_TJ-4LY_TG_1J-4iLG_2J.
\end{aligned}
}
\tag{30}
$$

For transparency, $U_T'''(0)=iY_T^3-2G_1Y_T-Y_TG_1-iG_2$. The multinomial fourth derivative of $U_P^*CU_T$ has coefficients $4,12,12,4$ on the terms containing $C'(0)$. Equation (29) kills those with $LJ$, $LY_TJ$, $LY_T^2J$, and the pure $LY_T^3J$. This proves (30) without replacing $G_1$ by a raw Yukawa rotation or assuming that $J$ is invariant under the internal Hamiltonian. The target derivatives $\dot G_P$ and $\ddot G_P$ multiply the vanished moments, so they do not remain in (30).

The actual first noncollinear internal derivative is now known from [the short-sector calculation](short-sector-higher-coupling.md#noncollinear-coefficient). In a parallel intrinsic frame, its one-root boson-to-fermion matrix element obeys

$$
(C_i^{\mathrm{CR}})'=
\frac{1}{2\sqrt{2r_\rho}}\gamma_i\gamma(n_\rho')\eta_{\rho,\mathrm{same}}.
\tag{31}
$$

It includes the fixed-slice Gauss-spin correction. For the unit middle bend the two short-root direction derivatives are $-\eta$ and $+\eta$; the long direction does not vary at first order. Time differentiation multiplies (31) by $\nu$. In the associated one-quantum Clifford convention it has the form

$$
G_{1,W}=\frac{i\nu}{4}
\left(\sqrt3Q\cdot\gamma(\eta)C_{\mathrm{other}}
+R\cdot\gamma(\eta)E_{\mathrm{other}}\right),
\qquad G_{1,U}=0,
\tag{32}
$$

with the orientation phase fixed by the primary matrix element (31). In particular, the derivative acts on the other collinear Cartan chirality. Its $R$ compression between leading active splitting images is zero, while its $Q$ compression is determined by the source Clifford intertwiner. This supplies an actual new input to (30), but does not evaluate every mixed word there.

The remaining uncomputed combination is precise: it contains the full canonical derivative $\dot B(0)J$, the undressed action $B(0)Y_TJ$, $LG_2J$, and the mixed words in (30) with $G_1$ and $C_3$. Knowledge of $B(0)J$ from the preceding cancellation does not determine $B(0)Y_TJ$, since $Y_TJ$ need not lie in the image of $J$. A selected nonzero $G_1$ or second-order entry does not establish a nonzero sum in (27).

## Symmetry

The exact unitary transpose plus perpendicular-reflection symmetry from [the generic contact theorem](generic-dark-contact-coefficient.md#physical-symmetry) fixes the planar ray and satisfies $\mathcal T_TJ=-J\mathcal T_P$. With the canonical equivariant dressing and source, it gives

$$
\boxed{\mathcal T_PD_P=-D_P\mathcal T_P.}
\tag{33}
$$

This excludes a nonzero scalar $D_P$. It permits nonscalar maps between the two symmetry sectors. The preceding coefficient was forced to be scalar by a separate Ward identity and velocity-support closure; that closure has not been established for (27). Equation (33) alone therefore proves neither cancellation nor survival of the next amplitude.

## Preparation correction

There is a concrete consequence of source covariance that does not require evaluating (27). Let $L_{P,\eta}$ now denote the geometric first merging derivative in the fixed unit bend direction; the $\eta$ in this subscript is the bend vector, rather than the source correction in (1). Write $\lambda$ for its one-orientation splitting Gram, so $\lambda=4$ at equal unit spacing. The actual decorated vertex obeys

$$
L_{P,\eta}L_{P,\eta}^*=2\lambda I_P,
\qquad L_{P,\eta}J=0.
\tag{34}
$$

The internal transport and divided dressing do not change the first interoccupation jet: their extra terms contain $C(0)=0$ or a quadratic principal gap. Consequently, putting $L_0=\dot A_{PT}(0)=\nu L_{P,\eta}$, one has $L_0L_0^*=2\lambda\nu^2I_P$. For any value of the canonical slope $D_P$ in (27), choose the physically changed local source

$$
\boxed{
\eta_{\mathrm{prep}}=-\frac{L_0^*D_P}{2\lambda\nu^2},
\qquad J^*\eta_{\mathrm{prep}}=0.
}
\tag{35}
$$

Then $D_P+L_0\eta_{\mathrm{prep}}=0$. The source $(J+h\eta_{\mathrm{prep}})(I+h^2\eta_{\mathrm{prep}}^*\eta_{\mathrm{prep}})^{-1/2}$ is exactly isometric and has the same leading dark inclusion $J$. Its dressed long-pair amplitude is $O(h^{7/4})$ by (7), whatever the uncanceled canonical $D_P$ may be.

This changes the physical preparation, whereas (20)–(22) merely change the representation of one preparation. It shows that a nonzero canonical slope could not by itself give a uniform $h^{5/3}$ lower bound over all order-$h$ corrected sources sharing the same leading dark polarization. It does not remove the slope for a fixed specified source or construct a global angularly admissible BFSS state.

## Cartan-linear tensor

The following additional coefficient is established in one orientation and helps specify the missing $B(0)Y_TJ$ term in (27). Its scope is narrower than the complete decorated source of the passage theorem. Work at equal unit spacing, in the canonical fixed-$e$ oscillator and off-resonant convention. Extract the slow-momentum-independent, Cartan-linear part $Q_{\mathrm{const}}$ of the effective $H_2$, with its physical factor $h^2$ removed. Its selected splitting is $U_{13}\to U_{12}\widehat\otimes U_{23}$, with a long bosonic input and a bosonic opposite long spectator. That spectator is inert in this calculation.

Set $\Gamma=\gamma^e$, $S=\ker(\Gamma+I)$ and $S'=\ker(\Gamma-I)$. The fast creator convention is $F_{ab}^\dagger=P_{\operatorname{sgn}(c_a-c_b)}\theta_{ab}$, and

$$
t_{ab}=\frac{B_{ab}^\dagger+B_{ba}}{\sqrt{2r_{ab}}},
\qquad
p_{ab}=i\sqrt{\frac{r_{ab}}2}(B_{ab}^\dagger-B_{ba}).
\tag{36}
$$

Write $\eta_{ab}=\theta_{aa}-\theta_{bb}$ and $\eta_{13}=\eta_{12}+\eta_{23}$. All Cartan spinors in the next tensor are projected to $S$, the same chirality as the short fast fermions. Output $BF$ means $B_{12,i}^\dagger F_{23}^\dagger$, and $FB$ means $F_{12}^\dagger B_{23,j}^\dagger$. Fast fermions precede Cartan factors. With $\gamma_w=\sum_iw_i\gamma_i$, the exact selected tensor is

$$
\boxed{
\begin{aligned}
(Q_{BF}w)_i
&=\frac1{\sqrt2}\left[
\frac32w_i\eta_{23}
+\frac14(\gamma_w\gamma_i)|_S\eta_{12}
-\frac18(\gamma_i\gamma_w)|_S\eta_{13}\right],\\
(Q_{FB}w)_j
&=\frac1{\sqrt2}\left[
-\frac32w_j\eta_{12}
-\frac14(\gamma_w\gamma_j)|_S\eta_{23}
+\frac18(\gamma_j\gamma_w)|_S\eta_{13}\right].
\end{aligned}
}
\tag{37}
$$

Here is the direct and virtual derivation in that convention. The relevant eliminated momenta are $G_{\mathrm{orb},ab}=-[t,p]_{ab}/(c_a-c_b)$ and $G_{\mathrm{spin},ab}=-i\theta_{ab}\cdot\eta_{ab}/(c_a-c_b)$. For $BF$, the $B_{13}(w)\to B_{12}(i)$ coefficient of $G_{\mathrm{orb},32}=-t_{31}\cdot p_{12}+p_{31}\cdot t_{12}$ is $-3iw_i/(2\sqrt2)$. Pairing with $G_{\mathrm{spin},23}=+i\theta_{23}\cdot\eta_{23}$ gives the first $BF$ term in (37). For $FB$, $G_{\mathrm{orb},21}=-t_{23}\cdot p_{31}+p_{23}\cdot t_{31}$ has coefficient $+3iw_j/(2\sqrt2)$; pairing with $G_{\mathrm{spin},12}=+i\theta_{12}\cdot\eta_{12}$ gives its opposite sign.

The two $BF$ virtual paths in $-PYQ(H_f-E)^{-1}QYP$ are as follows. First, a Cartan–root Yukawa insertion creates $B_{12}F_{21}$ beside $B_{13}$, at energy excess $2$; the three-root insertion then removes $B_{13},F_{21}$ and leaves $F_{23}$. Before the Schur minus sign and denominator its CAR coefficient is $-\gamma_w\gamma_i\eta_{12}/(2\sqrt2)$, yielding the $+1/4$ term in (37). In the reverse type of path, the three-root insertion creates $B_{12},F_{23},F_{31}$ beside $B_{13}$, at excess $4$; the Cartan–root insertion removes $B_{13},F_{31}$. Its coefficient before the Schur minus sign and denominator is $+\gamma_i\gamma_w\eta_{13}/(2\sqrt2)$, yielding the $-1/8$ term. Exchanging the two short roots gives the displayed $FB$ terms. No other Cartan-linear term has the required two-boson root transfer. These are actual direct and virtual coefficients, rather than a tensor inferred from the Ward cancellation.

To identify the perpendicular component, fix a real unit bend $u$ and let $K=K_{+,u}$ be the actual splitting derivative. Use its real convention

$$
\begin{aligned}
K_{BB,w;ij}&=-\tfrac12\delta_{ij}(u\cdot w)+u_iw_j+u_jw_i,\\
K_{FF,w}&=-\tfrac12\gamma^{u,w},\\
K_{BF,i}=K_{FB,i}&=\frac{u_iI+\tfrac12\gamma_u\gamma_i}{\sqrt2},
\qquad K^*K=4I.
\end{aligned}
\tag{38}
$$

Put $E_s=P_S\eta_{13}$, $\zeta_s=P_S(\eta_{12}-\eta_{23})$, and use subscript $o$ for their projections to $S'$. Contracting (37) with the mixed part of (38) gives

$$
\boxed{
K_F^*Q_Bw=\left[\tfrac12(\gamma_u\gamma_w)|_S-(u\cdot w)I\right]\zeta_s.
}
\tag{39}
$$

At $w=u$ its direct contribution is $-9\zeta_s/8$ and its virtual contribution is $+5\zeta_s/8$. Their sum is $-\zeta_s/2$, agreeing with the independently recorded selected compression in [the complete contact calculation](complete-dark-contact-coefficient.md#mixed-block). Thus (37) both extends and retains that earlier coefficient.

For an explicit relative-Clifford convention, use real triality matrices $g_i:S'\to S$, set $(G_A)_{\mu i}=(g_i)_{\mu A}$, and define

$$
q_A=i\begin{pmatrix}0&-G_A^t\\G_A&0\end{pmatrix},
\quad q_A^{(1)}=q_A\otimes I,
\quad q_A^{(2)}=P_f\otimes q_A,
\quad Q_A=\frac{q_A^{(1)}+q_A^{(2)}}{\sqrt2},
\quad R_A=\frac{q_A^{(1)}-q_A^{(2)}}{\sqrt2}.
\tag{40}
$$

Here $P_f$ is one-factor fast fermion parity. With the displayed graded creator ordering, direct contraction of (37)–(40) gives

$$
\boxed{
P_BQ_{\mathrm{const}}^*R_AKP_B
=-2iI_B(E_s^t\gamma_u)_A.
}
\tag{41}
$$

The transpose is the spinor contraction; no Cartan generator is replaced by an expectation value. Since $K^*R_AK=0$, the right side probes precisely the component of $Q_B$ perpendicular to $\operatorname{Ran}K$. That component can equivalently be reconstructed as $Q_B-K(K_F^*Q_B)/4$, using (37) and (39).

For a direct contraction proof, put $\gamma^{w,i}=\gamma_w\gamma_i-w_iI$ and

$$
A_i(w)=\tfrac34w_iI+\tfrac14\gamma^{w,i},
\qquad B_i(w)=-\tfrac58w_iI+\tfrac18\gamma^{w,i}.
$$

Equation (37) becomes $Q_{BF}=(A_iE_s+B_i\zeta_s)/\sqrt2$ and $Q_{FB}=(-A_iE_s+B_i\zeta_s)/\sqrt2$. The $BF$ and $FB$ components of $R_AK_Bw$ are respectively $-iT_i(w)_{\cdot A}/\sqrt2$ and $+iT_i(w)_{\cdot A}/\sqrt2$, where

$$
T_i(w)=\tfrac12\gamma_u\gamma_w\gamma_i
-(u\cdot w)\gamma_i+u_i\gamma_w+w_i\gamma_u.
$$

The Clifford relation gives $\sum_iA_i(v)^tT_i(w)=2(v\cdot w)\gamma_u$. The two $\zeta_s$ terms cancel, proving (41) for every bosonic polarization pair $v,w$. The adjoint in (41) is the Hilbert adjoint in the stated grading: if an odd fast map $M$ precedes an odd Cartan multiplier $\eta$, then $(M\eta)^*=-M^*\eta$. This sign must be retained when using formal operators in place of their parity-block coefficient matrices.

In this convention $Y_W=(i/2)\sum_A(Q_AE_{o,A}+R_A\zeta_{o,A})$ and $Y_U=(i/2)\sum_Aq_AE_{o,A}$. The intertwining of the collective generators therefore turns (41) into the exact selected mixed word

$$
\boxed{
P_BQ_{\mathrm{const}}^*(Y_WK-KY_U)P_B
=I_BE_s^t\gamma_u\zeta_o.
}
\tag{42}
$$

The new full tensor (37) has not been extended here to a fermionic opposite long spectator. Such an extension must retain both the $+4$ creation and $-4$ annihilation virtual branches; the earlier complete-contact note only records their CAR restoration for its selected compression. There is also a precise orientation obstruction to assembling a slope from these formulas: keeping the same global Cartan differences on the reversed chain gives $\eta_{21}=-\eta_{12}$, $\eta_{32}=-\eta_{23}$ and $\eta_{31}=-\eta_{13}$. Its collinear internal generator therefore has a minus sign relative to the displayed $+iQ\cdot E/2,+iR\cdot\zeta/2$ convention. Merely replacing $S$ by $S'$ would miss this sign. The corresponding reversed $Q_{\mathrm{const}}$, $G_1$, graded spectator order, endpoint/source dressing and the two terms of $J$ have not been synchronized here. Consequently (42) is a scoped input to $B(0)Y_TJ$, not the sum of that term and not a passage coefficient. The full slope (27) remains uncomputed.

## Scope

The new established result is (7), including its source covariance, explicit endpoint convention, and error bound. Equations (27) and (30) reduce the next actual BFSS scalar-ray question to a definite finite collection of canonical jets and mixed internal words. Their complete signed sum remains uncomputed. Spatial packet jets, physical angular projection, and propagation to an escaping channel remain additional tasks even if that sum is later found to be nonzero. The fixed-$N$ positive point-spectrum assertion remains unresolved.

The subsequent [symmetric next-passage calculation](symmetric-next-passage.md) evaluates the complete $BB\to BB$ compression of (27), obtaining $-iI_{64}\otimes E^t\gamma_u\zeta/\sqrt8$ and an explicit nonzero normalized witness. Other decorations remain uncomputed. The [angular seed calculation](angular-crossing-seed.md#next-slope-intersection) proves that the complete slope nevertheless annihilates the extremal Spin(7) source $(6,0,0)$ relevant to ordinary third row six. The [exact preparation theorem](exact-dark-preparation.md) strengthens (35) to an isometric $O(h)$ corrected source with exactly zero selected finite-window output.
