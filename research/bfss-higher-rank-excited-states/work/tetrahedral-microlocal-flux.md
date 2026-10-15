# Tetrahedral microlocal flux

Date: 2026-10-16. Batch: 047. Status: an exact high-frequency elliptic flux estimate and a full-sector obstruction to controlling characteristic flux by the global graph norm; pending independent review. The unit [ENTRY](../ENTRY.md) was reread fully. The [complete quartic operator and inherited domain](weighted-quartic-core-operator.md), [negative-plane graph estimate](negative-kinetic-plane-gap.md), and [intermediate shell estimate](tetrahedral-intermediate-cone.md) are accepted inputs. No coefficient certificate is rerun.

## Result

Write the actual operator as

$$
P_\lambda=\mathcal K_4-\lambda
=\frac12D_Y^{\mathsf T}G D_Y+W_\lambda(Y),
\qquad
G=\operatorname{diag}(I_5,I_{30}/2,-\mu I_7,-3\mu I_3/2),
\tag{1}
$$

where $Y=(s,b,c,a)$, $W_\lambda=\mathcal V_4 I+\mathcal F_1(s)+\mathcal F_r(b)-\lambda I$, and the fiber is the full finite-dimensional coefficient space of the inherited domain. The scalar potential has degree four and the Clifford term has degree one.

Two complementary statements hold.

* Elliptic high-frequency flux is controlled by the global residual and mass, without any derivative assumption on the collar. For a collar scale $\ell$, output radius $R$, and frequencies at least $M_0\ge K R^2$ separated from the kinetic null cone, the bound is

    $$
    \|\theta_R[P_\lambda,\chi]Q_{\mathrm{ell}}u\|
    \le C\left[\frac{\|P_\lambda u\|}{\ell M_0}
    +\frac{R^3}{\ell M_0^2}\|u\|\right].
    \tag{2}
    $$

* Characteristic flux can persist in a perturbation whose norm and residual both vanish. In every nonzero inherited sector, for $1\le\ell_R=o(R)$ there are $v_R$ in the actual compact smooth equivariant domain and invariant cutoffs $\chi_R=\chi(|s|/\ell_R)$ such that

    $$
    \|v_R\|\longrightarrow0,\qquad
    \sup_{|\lambda|\le L}\|P_\lambda v_R\|\longrightarrow0,
    \qquad
    \liminf_{R\to\infty}\|[P_\lambda,\chi_R]v_R\|>0.
    \tag{3}
    $$

The construction in (3) retains all 45 coordinates and the full Clifford action. It is a graph-small perturbation, not a normalized approximate eigenvector. It shows that global residual control and small collar mass do not imply small cutoff flux, even in the actual inherited sector. The angular refinement below places it in a shrinking tetrahedral tube in $(c,a)$ and replaces the cutoff by the actual outer positive-coordinate cutoff $\chi(|x|/\ell_R)$, $x=(s,b)$.

The companion [localization absorption argument](tetrahedral-localization-absorption.md) removes the internal core/intermediate interface using one smooth multiplier. Its outer $x$ collar remains. The refinement here reaches that outer collar while keeping the radial and tetrahedral-distance cutoff factors identically one on the constructed profile.

## Exact elliptic parametrix

Let $t(\xi)=\xi^{\mathsf T}G\xi/2$. Fix $\kappa>0$, a scalar output cutoff $\theta_R$ supported in $|Y|\le C_0R$, and a smooth scalar cutoff $\chi$ satisfying

$$
|\nabla\chi|\le C\ell^{-1},\qquad
|D^2\chi|\le C\ell^{-2}.
\tag{4}
$$

Assume $R\ge1$ and $\ell M_0\ge1$. The Fourier multiplier $Q_{\mathrm{ell}}$ has symbol supported where

$$
|\xi|\ge M_0,\qquad |t(\xi)|\ge\kappa|\xi|^2,
\tag{5}
$$

with a smooth homogeneous angular cutoff and standard dyadic radial cutoffs. Constants may depend on these fixed cutoffs, $\kappa,C_0,L$, and the accepted operator coefficients.

It suffices first to treat a dyadic multiplier $Q_M$ with $|\xi|\asymp M$. In left quantization, the exact symbol of $\theta_R[P_\lambda,\chi]Q_M$ is

$$
a(Y,\xi)=\theta_R(Y)
\left[-i(G\nabla\chi)\cdot\xi-\frac12\Delta_G\chi\right]\zeta_M(\xi).
\tag{6}
$$

On its support, choose $K$ sufficiently large that $M\ge KR^2$ implies

$$
\left\|\bigl(t(\xi)I+W_\lambda(Y)\bigr)^{-1}\right\|
\le C_\kappa M^{-2}.
\tag{7}
$$

This is a matrix inverse on the complete fiber. Define

$$
b(Y,\xi)=a(Y,\xi)\bigl(t(\xi)I+W_\lambda(Y)\bigr)^{-1}.
\tag{8}
$$

The inverse is needed only in a neighborhood of the support of $a$; extend the product smoothly by zero. For every fixed multi-index $\alpha$,

$$
\|\partial_\xi^\alpha b\|
\le\frac{C_\alpha}{\ell M^{1+|\alpha|}}.
\tag{9}
$$

The zeroth-order commutator term in (6) satisfies the same bound because $\ell M\ge1$.

Polynomiality makes the following left-quantized composition exact, rather than asymptotic:

$$
\operatorname{Op}(b)P_\lambda
=\operatorname{Op}(a)
+\sum_{1\le|\alpha|\le4}
\frac{(1/i)^{|\alpha|}}{\alpha!}
\operatorname{Op}\!\left[
(\partial_\xi^\alpha b)(\partial_Y^\alpha W_\lambda)
\right].
\tag{10}
$$

To see this directly, Taylor expand $W_\lambda(Y')$ about the output point $Y$ inside the oscillatory kernel. The expansion terminates at degree four, and integration by parts transfers each factor $Y'-Y$ to a $\xi$ derivative of $b$. The constant-coefficient kinetic term composes exactly as multiplication by $t$. In particular, (10) produces no spatial-cutoff derivative acting on $u$.

For a symbol supported in $|\xi|\asymp M$ whose $\xi$ derivatives are bounded by $A M^{-|\alpha|}$, repeated integration by parts in the kernel gives

$$
|K(Y,Y')|\le C_N A M^{45}(1+M|Y-Y'|)^{-N}.
\tag{11}
$$

Taking $N>45$ and applying the two Schur bounds yields operator norm at most $CA$. This argument does not require spatial derivatives of the symbol. Since

$$
\|\partial_Y^\alpha W_\lambda\|\le C R^{4-|\alpha|}
\quad(1\le|\alpha|\le4)
\tag{12}
$$

on the output support, (9)–(12) give

$$
\|\theta_R[P_\lambda,\chi]Q_Mu\|
\le C\left[\frac{\|P_\lambda u\|}{\ell M}
+\frac{R^3}{\ell M^2}\|u\|\right].
\tag{13}
$$

The dyadic sums of $M^{-1}$ and $M^{-2}$ are geometric, proving (2). For $M_0=KR^2$, the two coefficients in (2) are $O((\ell R^2)^{-1})$ and $O((\ell R)^{-1})$.

When $\theta_R,\chi$ and the Fourier cutoffs are invariant, the entire construction respects the inherited covariance. The inverse in (8) transforms by the full fiber unitary action. The bound therefore holds directly in each inherited sector and for arbitrary compact smooth test vectors; it is not another supported-cone estimate.

Equation (2) leaves frequencies $|\xi|\lesssim R^2$, where kinetic energy may balance the quartic potential, and the high-frequency sectors approaching $t(\xi)=0$. It supplies no estimate for those complementary sectors.

## Nonzero angular coefficient in the inherited sector

Fix any nonzero inherited compact smooth domain, including either $\mathcal D_{0,\pm}$ from the complete operator construction. The argument is independent of the fixed ordinary source type. The connected stabilizer and canonical conjugation act orthogonally within each of the four configuration blocks and by fixed unitaries on the full coefficient fiber. The [explicit half-return map](squeezed-quantum-core.md#compact-isotropic-base) is $B(s,c,a,b)=(-s,c,-a,-R_6b)$, which has the same block-preserving property. Thus all these actions preserve $|s|$, $|c|$, and both spherical Laplacians

$$
-\Delta_{S^4_s},\qquad -\Delta_{S^6_c}.
\tag{14}
$$

Start with a nonzero compact smooth section in this domain. Integrating its $s$ and $c$ radial variables against suitable scalar compact radial test functions gives a nonzero smooth coefficient on $S^4\times S^6\times\mathbb R^{33}_{a,b}$, compactly supported in $(a,b)$ and with exactly the same covariance. Such test functions exist because radial tensor products are total in the radial variables.

The joint spherical-harmonic projectors commute with every inherited action. Their orthogonal sum is the identity, so at least one pair of degrees $l_s,l_c$ gives a nonzero coefficient

$$
A(\omega_s,\omega_c,a,b),\qquad \|A\|_{L^2}=1,
\tag{15}
$$

with

$$
-\Delta_{S^4_s}A=l_s(l_s+3)A,\qquad
-\Delta_{S^6_c}A=l_c(l_c+5)A.
\tag{16}
$$

It remains smooth and compactly supported in $(a,b)$. Its values are in the complete coefficient fiber. This selection is used to construct test vectors; the full operator is not claimed to preserve these two angular degrees.

## Regular radial Helmholtz factor

For odd $d\in\{5,7\}$ and $l\ge0$, put $m=l+(d-3)/2$. Define the regular spherical Bessel functions by

$$
j_0(t)=\frac{\sin t}{t},\qquad
j_{m+1}(t)=\frac mt j_m(t)-j_m'(t),
\tag{17}
$$

with their smooth values at zero. The recurrence gives

$$
j_m(t)=\frac{t^m}{(2m+1)!!}+O(t^{m+2}),\qquad
j_m(t)=\frac{\sin(t-m\pi/2)}t+O(t^{-2})
\quad(t\to\infty),
\tag{18}
$$

and the differentiated large-$t$ expansion. These statements follow directly by induction from (17). Set

$$
F_{d,l,k}(r)=k r^{-(d-3)/2}j_m(kr).
\tag{19}
$$

The radial Helmholtz equation is exact:

$$
\left[\partial_r^2+\frac{d-1}{r}\partial_r
-\frac{l(l+d-2)}{r^2}\right]F_{d,l,k}
=-k^2F_{d,l,k}.
\tag{20}
$$

The small-$r$ expansion in (18) makes $F_{d,l,k}(r)Y_l(\omega)$ smooth at the origin. For $kr\gg1$,

$$
\begin{aligned}
F_{d,l,k}(r)
&=r^{-(d-1)/2}
\left[\sin(kr-m\pi/2)+O((kr)^{-1})\right],\\
F_{d,l,k}'(r)
&=k r^{-(d-1)/2}
\left[\cos(kr-m\pi/2)+O((kr)^{-1})\right].
\end{aligned}
\tag{21}
$$

Only fixed degrees occur, so the constants in these estimates are fixed throughout the construction.

## Actual full-operator perturbation

Write $\rho=|s|$ and $r_c=|c|$. Choose real smooth cutoffs $g_s,g_c$ such that $g_s=1$ on $[0,1]$ and vanishes for arguments at least two, while $g_c$ is nonzero and supported in $(1,2)$. The first cutoff is constant near zero, so its radial realization is smooth. Let

$$
k_s=\sqrt\mu M,\qquad k_c=M,
\tag{22}
$$

and define

$$
\begin{aligned}
\psi_{R,M}(Y)=\frac1{N_sN_c}&
g_s(\rho/R)g_c(r_c/R)
F_{5,l_s,k_s}(\rho)F_{7,l_c,k_c}(r_c)\\
&\times A(\omega_s,\omega_c,a,b),
\end{aligned}
\tag{23}
$$

where each $N$ is the corresponding radial $L^2$ norm with measure $r^{d-1}dr$. Then $\|\psi_{R,M}\|=1$ exactly, and $\psi_{R,M}$ belongs to the chosen compact smooth inherited domain.

As $MR\to\infty$, (18)–(21) and averaging of $\sin^2$ give

$$
\frac{N_s^2}{R}\longrightarrow\frac12\int_0^\infty g_s(t)^2dt,
\qquad
\frac{N_c^2}{R}\longrightarrow\frac12\int_0^\infty g_c(t)^2dt.
\tag{24}
$$

The interval $r\lesssim k^{-1}$ contributes $O(k^{-1})$ to the radial squared norm, so the regular origin in the $s$ factor causes no extra mass or boundary term.

Before inserting $g_s,g_c$, the $s,c$ kinetic terms cancel exactly on (23):

$$
\left(-\frac12\Delta_s+\frac\mu2\Delta_c\right)
\left(F_{5,l_s,k_s}F_{7,l_c,k_c}A\right)
=\frac{k_s^2-\mu k_c^2}{2}
F_{5,l_s,k_s}F_{7,l_c,k_c}A=0.
\tag{25}
$$

The radial cutoffs vary at scale $R$ where the derivatives in (21) have size $M$. The $(a,b)$ kinetic terms act on the fixed smooth coefficient $A$. On the full support, $|Y|\le C R$, so the complete quartic and Clifford multiplication terms have norm at most $CR^4$. Consequently

$$
\sup_{|\lambda|\le L}\|P_\lambda\psi_{R,M}\|
\le C\left(\frac MR+R^4\right)
\qquad(R\ge1,\ MR\gg1).
\tag{26}
$$

Every omitted term in this estimate is bounded by one of the displayed terms. In particular the Clifford matrices are applied to $A$ in their full fiber; they are not replaced by scalar expectations.

Take a fixed nonconstant smooth $\chi$ which is one near $[0,1]$ and zero for arguments at least two, and put

$$
\chi_R(Y)=\chi(\rho/\ell_R),\qquad
1\le\ell_R=o(R).
\tag{27}
$$

This cutoff is invariant under every inherited action. Its transition has $\rho\asymp\ell_R$, $r_c\asymp R$, and bounded $(a,b)$ on the support of (23), hence approaches the negative kinetic plane.

Since the whole potential commutes with $\chi_R$, the exact commutator on (23) is the $s$-kinetic expression

$$
[P_\lambda,\chi_R]
=-\frac{\chi'(\rho/\ell_R)}{\ell_R}\partial_\rho
-\frac12\left[
\frac{\chi''(\rho/\ell_R)}{\ell_R^2}
+\frac{4\chi'(\rho/\ell_R)}{\ell_R\rho}
\right].
\tag{28}
$$

Here $g_s=1$ on the transition for large $R$. From (21), (24), and averaging of $\cos^2$,

$$
\frac{\ell_RR}{M^2}
\|[P_\lambda,\chi_R]\psi_{R,M}\|^2
\longrightarrow
\mu\frac{\int_0^\infty|\chi'(t)|^2dt}
{\int_0^\infty g_s(t)^2dt}>0,
\tag{29}
$$

provided $M\ell_R\to\infty$. The zeroth-order terms in (28) are smaller by $O((M\ell_R)^{-1})$ relative to the leading derivative term. The collar mass of the normalized vector is of order $\sqrt{\ell_R/R}$.

Now set

$$
v_R=\frac{\sqrt{\ell_RR}}{M_R}\psi_{R,M_R},
\qquad
M_R\gg R^4\sqrt{\ell_RR}.
\tag{30}
$$

For instance, $M_R=R^6$ works for every family in (27). Equations (26) and (30) give

$$
\sup_{|\lambda|\le L}\|P_\lambda v_R\|
\le C\sqrt{\frac{\ell_R}{R}}
+C\frac{R^4\sqrt{\ell_RR}}{M_R}
\longrightarrow0.
\tag{31}
$$

The first term is the residual from the length-$R$ radial cutoffs; the second is the complete polynomial and Clifford contribution. Increasing $M_R$ suppresses the second term, while $\ell_R/R\to0$ suppresses the first. Moreover

$$
\|v_R\|=\frac{\sqrt{\ell_RR}}{M_R}\longrightarrow0,
\qquad
\|\mathbf1_{\{\ell_R\le|s|\le2\ell_R\}}v_R\|
\asymp\frac{\ell_R}{M_R}\longrightarrow0.
\tag{32}
$$

Equation (29) proves the positive flux limit in (3). Both kinetic blocks oscillate at frequency of order $M_R$, with exactly balanced signed kinetic eigenvalues. Thus this flux occupies the characteristic high-frequency regime left outside (2).

The flux can also grow. For any target amplitude $a_R\ge1$ satisfying

$$
a_R\sqrt{\ell_R/R}\longrightarrow0,
\qquad M_R\gg a_R R^4\sqrt{\ell_RR},
\tag{32a}
$$

replace $v_R$ by $a_R\sqrt{\ell_RR}\,\psi_{R,M_R}/M_R$. Its norm and full residual still tend to zero, while its cutoff flux is asymptotic to a positive constant times $a_R$. At $\ell_R=\epsilon R^{1/4}$, one may take $a_R=R^{1/4}$ and $M_R=R^6$: the transport-cutoff residual is $O(R^{-1/8})$, and the flux grows at the same $R^{1/4}$ scale as the existing widening-tube gap. Thus the obstruction is not confined to a fixed order-one flux.

## Tetrahedral angular localization

The preceding construction can be confined to the actual outer $x$ collar of the localized tetrahedral region. Let $\mathcal L=\mathcal C_c\cap S^6$ be the compact tetrahedral link, of codimension three in $S^6$. In a fixed tubular neighborhood let $\sigma(\omega_c)$ be its spherical distance. Choose an invariant smooth cutoff

$$
\eta_\delta(\omega_c)
=\eta\bigl(\sigma(\omega_c)^2/\delta^2\bigr),
\qquad
\eta=1\text{ near zero},\quad
\operatorname{supp}\eta\subset[0,1).
\tag{32b}
$$

The squared distance is smooth there. The tetrahedral link is preserved by the inherited actions, including $c\mapsto-c$, so this cutoff preserves all covariance conditions.

Regard the fixed coefficient $A$ in (15) as a finite-harmonic function of $\omega_c$ with values in the Hilbert space of $(\omega_s,a,b)$ and fiber variables. It is analytic in $\omega_c$. There is a finite first nonzero normal Taylor order $m$ along $\mathcal L$: otherwise every normal jet would vanish along the link, analyticity would make $A$ vanish in an open neighborhood, and its finite harmonic expansion would vanish identically. Lower normal Taylor coefficients vanish everywhere on $\mathcal L$, while the order-$m$ coefficient is nonzero on some open patch.

Tubular coordinates and the substitution of the normal variable by $\delta\nu$ therefore give

$$
\|\eta_\delta A\|^2
=\delta^{2m+3}(c_A+O(\delta)),\qquad c_A>0.
\tag{32c}
$$

The exponent three is the normal dimension. The positive coefficient is the integral of the squared first nonzero homogeneous normal jet against the fixed cutoff. Define

$$
A_\delta=\frac{\eta_\delta A}{\|\eta_\delta A\|}.
\tag{32d}
$$

Taylor expansion and the product rule then imply

$$
\|\nabla_{S^6}^{j}A_\delta\|\le C\delta^{-j}
\quad(j=1,2),\qquad
\|D_{a,b}^{\alpha}A_\delta\|\le C_\alpha
\quad\text{for each fixed }\alpha.
\tag{32e}
$$

For the second estimate, the lower normal jets also vanish after every fixed $(a,b)$ derivative, because those jets vanish identically as smooth coefficients. Their Taylor bounds retain the factor $\delta^m$, which cancels the normalization in (32c). No uniform estimate over growing angular degrees is used: the original degree $l_c$ is fixed. The $s$ spherical-harmonic equation in (16) remains exact after this multiplication.

Replace $A$ in (23) by $A_{\delta_R}$, with

$$
\delta_R=D_R/R,\qquad 1\ll D_R\ll R.
\tag{32f}
$$

Keep the same regular radial factor $F_{7,l_c,M}$. Its exact kinetic cancellation now has the additional term

$$
\frac\mu{2r_c^2}
F_{5,l_s,k_s}F_{7,l_c,k_c}
\bigl(\Delta_{S^6}+l_c(l_c+5)\bigr)A_{\delta_R}.
\tag{32g}
$$

Its norm after radial normalization is $O(R^{-2}\delta_R^{-2})=O(D_R^{-2})$. There is no term proportional to $M$ from angular localization: angular gradients are orthogonal to the radial oscillation. The bounded $(a,b)$ derivative estimates in (32e) retain all the previous kinetic bounds. Thus (26) becomes

$$
\sup_{|\lambda|\le L}\|P_\lambda\psi_{R,M}\|
\le C\left(\frac MR+R^4+D_R^{-2}\right).
\tag{32h}
$$

The normalization and flux asymptotics (24), (29) are unchanged, since $\|A_{\delta_R}\|=1$. On the support, $|c|\asymp R$, $(a,b)$ remains in a fixed compact set, and

$$
d=\operatorname{dist}((c,a),\mathcal Z)\le C D_R.
\tag{32i}
$$

Now assume $\ell_R\to\infty$ and replace the cutoff in (27) by

$$
\widetilde\chi_R(Y)=\chi\bigl(|x|/\ell_R\bigr),\qquad x=(s,b).
\tag{32j}
$$

Because $b$ stays bounded, on its transition $|x|=\rho+O(\ell_R^{-1})$ and the radial-$s$ derivative coefficient differs from that in (28) by $O(\ell_R^{-3})$. The extra $b$ derivative acts on $A_{\delta_R}$ with uniformly bounded norm by (32e). It follows that the flux in (29) has the same leading asymptotic for $\widetilde\chi_R$. More explicitly, for the target-amplitude perturbation following (32a), the commutator difference is

$$
\|([P_\lambda,\widetilde\chi_R]-[P_\lambda,\chi_R])v_R\|
\le C a_R\left(\ell_R^{-2}+(M_R\ell_R)^{-1}\right)
=o(a_R).
\tag{32k}
$$

Choose $D_R$ and $\ell_R$ to be small fixed multiples of $R^{1/4}$. A radial cutoff can be identically one on the fixed $c$ annulus in (23), and a tetrahedral-distance cutoff can be identically one on (32i), for example with distance parameter $D_*=R^\beta$, $1/4<\beta<1/2$. Fixed rescaling of the radial annulus places it inside the plateau of the radial factor in the [localization absorption cutoff](tetrahedral-localization-absorption.md#outer-localization-for-an-arbitrary-candidate). Their commutators vanish on the constructed profile. The sole remaining commutator is the actual outer $x$ collar (32j), up to an immaterial change of its fixed scalar profile when the cutoff is written in $|x|^2$.

Taking $a_R=R^{1/4}$ and $M_R=R^6$ still gives a graph-small perturbation and an outer-collar flux of order $R^{1/4}$. The new angular error in (32h) is smaller than the already retained $R^4$ term. The profile is not supported inside the outer $x$ cutoff: its $s$ extent is of order $R$, as required for the small transport-cutoff residual. Therefore this construction does not conflict with the supported tetrahedral gap.

## Consequence for an arbitrary candidate

Suppose, conditionally, that $u_R$ is a normalized approximate-eigenvector family in the same inherited sector with bounded real energies and residual tending to zero. Adding either $v_R$ or $-v_R$ preserves its normalization asymptotically and preserves the small residual. The parallelogram identity gives

$$
\max_{\sigma=\pm1}
\|[P_\lambda,\chi_R]\bigl(u_R+\sigma v_R\bigr)\|
\ge\|[P_\lambda,\chi_R]v_R\|.
\tag{33}
$$

After normalizing, at least one perturbed candidate therefore still has a collar flux bounded below. The added collar mass tends to zero. Thus a claim that all normalized small-residual candidates automatically have small flux across these invariant collars is false whenever such candidates exist. The perturbation itself supplies no evidence for their existence.

The construction also rules out a uniform estimate of the form

$$
\|[P_\lambda,\chi_R]u\|
\le C\bigl(\|P_\lambda u\|+\|u\|\bigr)
\tag{34}
$$

with $C$ independent of $R$ on this cutoff family, and hence rules out an argument based only on global graph continuity and small collar mass. An estimate with additional momentum, transport, or candidate-selection information is not contradicted.

## Characteristic escape and its limit

There is still a useful classical statement. For sufficiently large fixed $K$ and small fixed $\delta$, a scalar characteristic of

$$
p_\lambda(Y,\xi)=t(\xi)+\mathcal V_4(Y)-\lambda
\tag{35}
$$

starting at $|z|\asymp R$, $|x|\le\delta R$, and $|\xi|=M\ge KR^2$ leaves the narrow negative-plane cone within time $O(\delta R/M)$, while $|z|$ remains comparable to $R$. Indeed $t(\xi)=O(R^4)$ forces both signed momentum blocks to have size comparable to $M$, so the initial $x$ velocity has magnitude at least $cM$. Over that time the quartic force changes momentum by only $O(\delta R^4/M)$, a small fraction of $M$. Projection along the initial $x$ velocity therefore forces exit. This identifies an exit from the present negative-plane neighborhood, not entry into a region with an established global spectral estimate.

For a hypothetical normalized candidate, set $Y=Ry$, $h=(RM)^{-1}$ and divide the operator by $M^2$. Its scalar principal symbol is

$$
\frac12\eta^{\mathsf T}G\eta
+\frac{R^4}{M^2}\mathcal V_4(y),
\tag{36}
$$

and the Clifford coefficient is $h(R^2/M)\mathcal F(y)$, bounded at subprincipal order. The rescaled residual divided by $h$ is $(R/M)\|P_\lambda u_R\|\to0$. If a compact phase-space region carries nonvanishing mass, the scalar commutator identity gives transport of the trace defect measure along (36); the leading matrix commutator disappears for a scalar test observable. This agrees with the classical exit calculation.

The perturbation (30) has zero limiting mass in every such measure, although its cutoff flux stays nonzero. Consequently ordinary mass defect measures and classical exit alone do not finish arbitrary-candidate localization. The positive outcome is the unconditional elimination of elliptic high-frequency flux in (2); the unresolved part is characteristic flux, including contributions invisible to mass measures.
