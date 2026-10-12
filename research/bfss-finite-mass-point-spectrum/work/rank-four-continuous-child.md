# Rank-four continuous child observation

## Result

The actual reduced SU(3) limiting-absorption theorem supplies a linear-radius local smoothing estimate on each compact positive child-energy interval separated from the positive SU(2) point thresholds. The endpoint follows from the conjugate-operator Besov theorem already used in [Rank-three reduced limiting absorption](rank-three-lap.md#abstract-theorem-and-physical-weight), together with its actual position-to-conjugate-operator mapping. It is stronger than substituting a compact cutoff into a position estimate with exponent strictly greater than one half.

This endpoint can be inserted into the complete actual SU(4) $3+1$ coefficient equation. It gives a first center moment after a fixed spatial observation of the continuous SU(3) child. It also controls a growing observation of radius $L_j$ on a center annulus of radius $R_j$, with squared weight $R_j/L_j$. Both conclusions hold for the scalar-synthesized coefficient and the original physical root coefficient. The latter statement uses the actual quadratic Gram kernel and only the established child point moments $p<5/2$.

Thus $L_j\asymp R_j^\alpha$, $0\le\alpha<1$, gives center norm weight $(1-\alpha)/2$ on the observed coefficient. At a linear child radius, the weight is bounded. The estimate does not close the deep coarse-channel pairing in [Shared child assembly](shared-child-assembly.md#result), and does not prove a full SU(4) first moment. The child-energy filter remains supported away from zero and the SU(2) point thresholds. No threshold extension from another calculation is assumed here.

This is a new twenty-second-batch derivation, pending independent review. The actual source-ball and Gram recovery calculations were developed with the frame-free-connection subagent.

## Physical endpoint

Write

$$
h=H_3,\qquad R=\langle x\rangle,\qquad
\mathcal T_2=\sigma_{\rm pp}(H_2)\cap(0,\infty).
\tag{1}
$$

Choose compact positive intervals $J\Subset J_0\Subset(0,\infty)\setminus\mathcal T_2$, with the first inclusion denoting a buffer. Let $P_*$ be the true finite point projection of $h$ on $J_0$, and put $\Pi=1-P_*$. A finite union of such intervals is treated by a finite partition of the energy filter.

The accepted physical proof provides a self-adjoint $A^\sharp$ commuting with $\Pi$, its restriction $A_{\rm red}$ to $\Pi\mathcal H_3$, and

$$
\|A^\sharp v\|+\|v\|\le C\|Rv\|,\qquad v\in D(R).
\tag{2}
$$

It also verifies the strict local Mourre hypotheses and the regularity required by the abstract Besov theorem. For

$$
\mathcal B_A=(\Pi\mathcal H_3,D(A_{\rm red}))_{1/2,1},
\tag{3}
$$

that theorem gives, on a finite local cover of $J$,

$$
\sup_{\lambda\in J,\ 0<|\eta|\le1}
\|(h_{\rm red}-\lambda-i\eta)^{-1}\|_{\mathcal B_A\to\mathcal B_A^*}
\le C_J.
\tag{4}
$$

This uses the endpoint theorem stated in the accepted LAP note, rather than inferring an endpoint from its displayed $R^{-s}$ bound for $s>1/2$.

Set $\mathcal B_R=(\mathcal H_3,D(R))_{1/2,1}$. The map $\Pi$ is bounded from $\mathcal H_3$ to $\Pi\mathcal H_3$. It is also bounded from $D(R)$ to $D(A_{\rm red})$: since $\Pi$ reduces $A^\sharp$,

$$
A_{\rm red}\Pi v=\Pi A^\sharp v,\qquad
\|\Pi v\|_{D(A_{\rm red})}\le C\|Rv\|.
\tag{5}
$$

Real interpolation and duality therefore give the actual physical endpoint

$$
\boxed{
\sup_{\lambda\in J,\ 0<|\eta|\le1}
\|\Pi(h-\lambda-i\eta)^{-1}\Pi\|_{\mathcal B_R\to\mathcal B_R^*}
\le C_J.
}
\tag{6}
$$

There is no commutation of a position multiplier with $\Pi$ in this argument.

For dyadic spectral shells $E_k=\mathbf1_{[2^k,2^{k+1})}(R)$, with the innermost shell adjusted at $R=1$, the physical interpolation norm and its dual are equivalent to

$$
\|v\|_{\mathcal B_R}\asymp
\sum_{k\ge0}2^{k/2}\|E_kv\|,\qquad
\|w\|_{\mathcal B_R^*}\asymp
\sup_{k\ge0}2^{-k/2}\|E_kw\|.
\tag{7}
$$

For completeness, the Hilbert-pair $K$-functional is equivalent to
$[\sum_k\min(1,t^2 2^{2k})\|E_kv\|^2]^{1/2}$.
Integration against $t^{-1/2}dt/t$, or its dyadic equivalent followed by the two geometric sums on either side of $t2^k=1$, gives (7). Thus the endpoint is in the actual child radius.

Let $0\le\chi\le1$ be a fixed smooth radial cutoff, equal to one on $|x|\le1$ and supported in $|x|\le2$, and write $\chi_L(x)=\chi(x/L)$ for $L\ge1$. Cauchy--Schwarz and $\sum_{2^k\lesssim L}2^k\lesssim L$ give

$$
\|\chi_L v\|_{\mathcal B_R}\le C L^{1/2}\|v\|,\qquad
\|\chi_L w\|\le C L^{1/2}\|w\|_{\mathcal B_R^*}.
\tag{8}
$$

Consequently

$$
\boxed{
\sup_{\lambda\in J,\ 0<|\eta|\le1}
\|\chi_L\Pi(h-\lambda-i\eta)^{-1}\Pi\chi_L\|
\le C_J L.
}
\tag{9}
$$

The same estimate with $P_c(h)$ follows by subtracting the point projection outside $J_0$, whose resolvent is uniformly bounded near $J$ on the unweighted Hilbert space. It does not require a weighted mapping theorem for the full continuous projection.

## Smoothing and escape

Fix real $g\in C_c^\infty(\operatorname{int}J)$ and define

$$
G=g(h)\Pi=g(h)P_c(h),\qquad B_L=\chi_LG.
\tag{10}
$$

The equality follows from the support of $g$. Stone's formula applied to (9) bounds the localized continuous spectral density. Multiplication by $g(\lambda)^2$, followed by the spectral Plancherel identity, gives

$$
\boxed{
\int_{\mathbb R}\|B_Le^{-ith}v\|^2\,dt
\le C_g L\|v\|^2.
}
\tag{11}
$$

In this step the spectral multiplier is evaluated on the energy variable in the density; it is not commuted through $\chi_L$. Equivalently, the dual Plancherel identity gives a bounded adjoint map from $L^2(\mathbb R;\mathcal H_3)$ to $\mathcal H_3$, with squared norm at most $C_gL$.

For one actual odd child charge $M=Q_{3,\alpha}$, $M^2=h$, set

$$
A_L=\int_0^\infty e^{-ith}G\chi_L^2G e^{ith}\,dt.
\tag{12}
$$

The integral is a monotone strong limit of positive bounded forms. Equation (11) proves

$$
0\le A_L\le C_gL,\qquad
\|hA_L\|+\|A_Lh\|+\|MA_L\|+\|A_LM\|\le C_gL.
\tag{13}
$$

Here both sides of $A_L$ are spectrally supported in the fixed compact support of $g$; the constant includes its upper endpoint. The finite-time commutator, followed by the smoothing limit, gives exactly

$$
\boxed{i[h,A_L]=G\chi_L^2G.}
\tag{14}
$$

Indeed the omitted finite-time endpoint is a positive operator with integrable, uniformly continuous scalar matrix elements, hence tends strongly to zero. This is the bounded escape construction of [Local child propagation](continuous-child-channel.md#bounded-escape-observable), now with the actual SU(3) child. The observable is even and commutes with the center Clifford matrices. It need not commute with $M$.

The radius dependence can also be differentiated. The $k$th $L$ derivative of $\chi_L$ is $L^{-k}$ times a uniformly bounded compact radial profile. Polarizing (11) for these profiles in the integral (12) yields

$$
\|\partial_L^k A_L\|\le C_{g,k}L^{1-k},
\qquad k=0,1,2.
\tag{15}
$$

In particular a later substitution $L=L(c)$ produces center derivatives of the observable. They are not zero and are not absorbed into (14).

## Complete actual coefficient

Let $H_4\Psi=\varepsilon\Psi$, $0<\varepsilon\le E$, and choose the fixed physical root radius above the accepted exterior scales. Use the full $3+1$ root row and same-type scalar column from [Shared child assembly](shared-child-assembly.md#actual-positive-rank-three-point-channel):

$$
\eta_{31}=F_{31}\Psi,\qquad
u=V_{31}^*\eta_{31},\qquad
D_\alpha=Q_{3,\alpha}+\Pi_3D_{c,\alpha},\qquad
\rho=\langle c\rangle,\quad \Omega=(1+|x|^2+|c|^2)^{1/2}.
\tag{16}
$$

With the scalar connection $C_{31,\alpha}$ defined by the full internal-dependent column, the exact canonical source is

$$
\begin{aligned}
(D_\alpha-q\Gamma_\alpha)u&=f_\alpha,\qquad q=\sqrt\varepsilon,\\
f_\alpha=V_{31}^*\bigl[
s_{31,\alpha}+K_{31,0,\alpha}\eta_0+K_{31,22,\alpha}\eta_{22}
&+(K_{31,31,\alpha}-C_{31,\alpha}
-\widetilde W_{31,\alpha})\eta_{31}\bigr].
\end{aligned}
\tag{17}
$$

All same-type labels and ordered-block identifications remain in this formula. The critical row between different coarse types is present. The complete source theorem and canonical analysis give

$$
\boxed{
\|\Omega f_\alpha\|+\|u\|+\|Q_{3,\alpha}u\|+\|\nabla_cu\|
+\|\eta_{31}\|+\|\nabla_c\eta_{31}\|
\le C_{E,R_0}\|\Psi\|.
}
\tag{18}
$$

The intrinsic source has weight $5/2$, but the retained critical row in (17) is assigned only its proved global one-power bound. For example, the weighted bound for the inherited correction is [Recursive eigenstate source, equation (4)](recursive-eigenstate-source.md#result). The scalar column commutes with $\Omega$, and its commutator has the same inverse-radius order. The core output is at bounded radius. These facts prove the source part of (18); the ordinary product sum of squares proves its graph part.

Diagonalize one right involution $\Gamma_\alpha$. Each component obeys

$$
(D-q_\pm)u=f,\qquad q_\pm=\pm\sqrt\varepsilon,\qquad
D^2=h-\tfrac12\Delta_c.
\tag{19}
$$

For a bounded even child observation $B$ with smoothing constant $S$, the center-weighted form calculation in [Local child propagation](continuous-child-channel.md#center-weighted-form-identity) gives

$$
\begin{aligned}
\|\rho^{1/2}Bu\|^2
\le C S\bigl[
\|\rho f\|\{\|\nabla_cu\|+(1+|q_\pm|+\sqrt b)\|u\|\}
+\|\nabla_cu\|\|u\|\bigr],
\end{aligned}
\tag{20}
$$

where $b$ bounds the child energy in $B$. To retain the source and current explicitly, use $w_T=T\rho/(T+\rho)$ and test the charge-induced Hamiltonian form with $w_TAu$. Its commutator is

$$
i[h-\Delta_c/2,w_TA]=w_TB^*B+i[-\Delta_c/2,w_T]A.
\tag{21}
$$

The latter expectation is bounded by $C\|A\|\|\nabla_cu\|\|u\|$, while the source pairing is bounded after moving $w_T$ to the undifferentiated $f$. No derivative of $f$, no first moment of $u$, and no localized child equation are used. Passing through bounded weights proves (20).

Equations (11), (18), and (20) yield the actual fixed-observation result

$$
\boxed{
\|\rho^{1/2}\chi_LG u\|^2\le C_{E,R_0,g}L\|\Psi\|^2,
\qquad L\ge1,\quad 0<\varepsilon\le E.
}
\tag{22}
$$

The constants may depend on the child nonthreshold window, but have no parent-threshold denominator. The finite actual Clifford multiplet changes only the fixed multiplicity constant.

## Source on a child ball

There is a stronger local source statement which is useful for identifying what the observation does and does not achieve. The collapsed-child quadratic kernel from the preceding shared-assembly proof gives, uniformly for $L\ge1$,

$$
\boxed{
\|\rho^{5/2}\chi_Lf_\alpha\|
\le C_{E,R_0}(1+L)^{3/2}\|\Psi\|.
}
\tag{23}
$$

Here is the radius accounting. For $\rho\le C_a(R_*+L)$, the bound follows from
$\rho^{5/2}\le C_a(R_*+L)^{3/2}\Omega$
and (18). For larger $\rho$ the observation lies in the small $3+1$ tube. Other-type output vanishes there by the actual spectral-cut support separation. In the retained same-type row, the frozen cross-axis discrepancy is $O(|x|^2/\rho^2)$ and the actual diagonal is $O(|x|^2/\rho^3)$. Inserting the connection supplies one additional inverse radius. Thus their weighted amplitude on the ball is at most

$$
\rho^{5/2}\frac{|x|^2}{\rho^3}
\le C L^2\rho^{-1/2}\le C_a(1+L)^{3/2}.
\tag{24}
$$

The retained principal reslice term is $\rho^{-3}\nabla_{x,c}$, so its desired weight asks only for the already available physical derivative norm with weight $-1/2$. Normalization, spin, gate, and nonlinear Gaussian terms have the accepted $\rho^{-5/2}$ source order. The full scalar connection is subtracted exactly in (17), and no unprojected curvature improvement for a general noncommuting SU(3) child is required.

Summing (23) over dyadic child shells gives

$$
\|\rho^{5/2}R^{-s}f_\alpha\|
\le C_{s,E,R_0}\|\Psi\|,\qquad s>3/2.
\tag{25}
$$

For $3/2<s<p<5/2$, the actual finite child point moment $\|R^pP_*\|<\infty$ implies $\|\rho^{5/2}P_*f_\alpha\|<\infty$. This agrees with the previously established complete point-row estimate. It uses the proved finite moment instead of an assumed Schwartz tail.

The filtered version of (23) will follow from the locality estimates below:

$$
\|\rho^{5/2}\chi_LG f_\alpha\|
\le C_{E,R_0,g}(1+L)^{3/2}\|\Psi\|.
\tag{26}
$$

This is a statement about an observed source. The equation for $\chi_LGu$ additionally has the physical commutator $[D,\chi_L]Gu$. It is not legitimate to omit that term and apply threshold division to (26) alone.

## Locality with finite point decay

For $\varphi(t)=g(t^2)$, the physical charge $M$ has finite propagation speed, since its scalar-cutoff commutator is its bounded Clifford symbol. Fourier functional calculus therefore gives, for $T\ge4L+1$,

$$
\|\chi_Lg(h)\mathbf1_{R\ge T}\|\le C_{N,g}T^{-N}
\quad\text{for every fixed }N.
\tag{27}
$$

This is the same physical finite-propagation argument as in [Local child propagation](continuous-child-channel.md#locality-of-the-child-energy-filter); the zeroth-order matrix potential commutes with scalar radius cutoffs at rank three as well.

Fix $2<p<5/2$. The actual rank-three point theorem gives $\|R^pP_*\|<\infty$, and hence

$$
\boxed{
\|\chi_LG\mathbf1_{R\ge T}\|
\le C_{N,g}T^{-N}+C_{p,g}T^{-p},\qquad T\ge4L+1.
}
\tag{28}
$$

Only the smooth-filter contribution has an arbitrary inverse power. The finite point term has the displayed finite power. Taking adjoints and summing shells gives the weighted rows needed here:

$$
\|\chi_LG R^k\|+\|R^kG\chi_L\|
\le C_{g,k}(1+L)^k,\qquad 0\le k\le2.
\tag{29}
$$

The child Hamiltonian has the physical form $-\Delta_x/2+V+Y$, with $V\ge0$ and $Y\ge-C R$. Since $G\chi_L$ has bounded child energy, (29) at $k=1/2$ proves

$$
\|\nabla_xG\chi_L\|^2
\le C\bigl(\|h^{1/2}G\chi_L\|^2+\|R^{1/2}G\chi_L\|^2\bigr)
\le C_g(1+L).
\tag{30}
$$

Thus the derivative of an observed test vector can be used in an actual Gram row; no unweighted derivative of an arbitrary coefficient is being assumed.

To prove (26), split the input to $g(h)$ at child radius $8L$. The near input is bounded by (23) at radius $8L$. Each distant dyadic shell has source norm at most its radius to the power $3/2$ by (23), while (27) supplies an arbitrarily large inverse power. The resulting sum is bounded by $C(1+L)^{3/2}$. The subtracted point contribution is already bounded by (25) and $\|R^sP_*\|<\infty$, with $3/2<s<p$. All these child operators commute with the center weight.

## Growing observation

Let $\theta_j(c)$ be a smooth quadratic dyadic center partition with bounded overlap, center radii $R_j\asymp2^j$, and $|\nabla_c\theta_j|\le C/R_j$. Include a fixed inner ball in the first term. Let $L_j\ge1$ be arbitrary. The exact equation for $u_j=\theta_ju$ is

$$
(D-q_\pm)u_j=f_j,\qquad
f_j=\theta_jf+[D,\theta_j]u.
\tag{31}
$$

Apply (20) with $B_{L_j}$ and divide by $L_j$. The smoothing constant cancels this denominator. The center-annular cutoff remains in $f_j$, and

$$
\sum_j\|\rho f_j\|^2\le
C(\|\rho f\|^2+\|u\|^2),\qquad
\sum_j(\|u_j\|^2+\|\nabla_cu_j\|^2)
\le C(\|u\|^2+\|\nabla_cu\|^2).
\tag{32}
$$

Cauchy--Schwarz in $j$, followed by (18), now proves

$$
\boxed{
\sum_j\frac{R_j}{L_j}
\|\theta_j\chi_{L_j}Gu\|^2
\le C_{E,R_0,g}\|\Psi\|^2.
}
\tag{33}
$$

The constant is independent of the sequence of observation radii. This proof has not made $L$ a differentiable function inside $A_L$; it uses exact annular charge equations and explicitly pays their commutators.

## Actual coefficient recovery

Write $\eta=\eta_{31}$, $V=V_{31}$, and $z=(1-VV^*)\eta$. On the small $3+1$ tube the full actual scalar column agrees with $V$. At the collapsed child its value $V_\infty(c)=V(0,c)$ is a unit column, independent of $x$, and gauge invariance gives

$$
\|V(x,c)-V_\infty(c)\|
\le C\min\{|x|^2/\rho^2,1\}.
\tag{34}
$$

The vanishing first jet follows because the adjoint SU(3) representation has no invariant linear functional at the collapsed child. Equation (29) therefore gives, on a center annulus of radius $R_j$,

$$
\|\chi_LG^\oplus(V-V_\infty)\|
\le C_g(1+L)^2/R_j^2.
\tag{35}
$$

This is a row estimate with the full scalar multiplier on its right; $G$ is not commuted through $V$.

The compatibility remainder is recovered from the actual physical Gram identity. For the whole root frame $F$ and $\Delta=(1-F^*F)\Psi$,

$$
z=(F\Delta)_{31}
+(FF^*)_{31,0}\eta_0+(FF^*)_{31,22}\eta_{22}
+\bigl((FF^*)_{31,31}-VV^*\bigr)\eta.
\tag{36}
$$

The normal discard has its accepted physical $3/2$ moment. The core term has bounded output radius. On the enlarged small coarse tube the other-type row has zero output. On the complementary output-child region its observed norm is paid by (28).

It remains to quantify the near same-type Gram row. Its actual frozen amplitude is $O(|x|^2/\rho^2)$, and its normalization, spin, and nonlinear slice errors are $O(\rho^{-3/2})$. The retained-coordinate translation is $O(\rho^{-2}\nabla_{x,c})$. Applying $B_L=\chi_LG$ on the output and using the adjoint row, the internal translation moves its derivative onto $B_L^*=G\chi_L$. Equations (29)--(30) give respectively

$$
\frac{C_g(1+L)^2}{R_j^2},\qquad
CR_j^{-3/2},\qquad
\frac{C_g(1+\sqrt L)}{R_j^2}
\tag{37}
$$

as its quadratic-amplitude, nonprincipal, and internal-translation bounds. The remaining center translation costs $CR_j^{-2}\|\nabla_c\eta\|$ on a buffered annulus. The actual near-diagonal kernel and its adjoint have the same scaled derivative bounds; integrating the translation by parts also differentiates its amplitude, producing terms already of the latter two orders. Gaussian tails and the fixed collar have the accepted higher-order bounds. The label estimates use the normalized derivative budget, rather than a count of charts.

Choose the small coarse parameter $a$ once. For $1\le L\le aR_j/8$, the support of the observation and the complementary output-child region are separated by a fixed fraction of $R_j$. Equations (28) and (36)--(37) give

$$
\begin{aligned}
\|\theta_j\chi_LG^\oplus z\|
\le C\left[
\frac{(1+L)^2}{R_j^2}+R_j^{-3/2}+R_j^{-p}
\right]\mathcal N_j+d_j,\\
\sum_j\mathcal N_j^2\le C_{E,R_0}\|\Psi\|^2,\qquad
\sum_jR_j^3d_j^2\le C_{E,R_0}\|\Psi\|^2.
\end{aligned}
\tag{38}
$$

Here $\mathcal N_j$ collects ordinary coefficient and center-graph norms on finitely enlarged annuli, including the bounded far-output remainder. The term $d_j$ is the weighted extraction of the physical discard; fixed-radius core contributions can be added to finitely many terms. The smooth-filter tail in (28) was chosen with exponent at least $p$. No deep unprojected $3/2$ graph bound for $z$ has been invoked.

Multiplication by $(R_j/L_j)^{1/2}$ is harmless in (38): its first coefficient is bounded by a constant times $(L_j/R_j)^{3/2}$, and the other coefficients are bounded for $R_j,L_j\ge1$. The same statement follows from (35) for the scalar error. Finally,

$$
\chi_LG^\oplus\eta
=V_\infty\chi_LGu
+\chi_LG^\oplus(V-V_\infty)u
+\chi_LG^\oplus z.
\tag{39}
$$

Combining (33), (35), and (38)--(39) proves the corresponding estimate for the actual unsynthesized coefficient:

$$
\boxed{
\sum_j\frac{R_j}{L_j}
\|\theta_j\chi_{L_j}G^\oplus\eta_{31}\|^2
\le C_{E,R_0,g}\|\Psi\|^2,
\quad 1\le L_j\le aR_j/8
}
\tag{40}
$$

outside the fixed inner ball. For fixed $L$, the omitted center region $R_j\lesssim L$ has weight $\rho/L\lesssim1$ and is controlled by the ordinary norm. Thus

$$
\boxed{
\|\rho^{1/2}\chi_LG^\oplus F_{31}\Psi\|^2
\le C_{E,R_0,g}L\|\Psi\|^2,\qquad L\ge1.
}
\tag{41}
$$

The same fixed and growing estimates hold with $g(h)$ in place of $G$: add the finitely many actual positive SU(3) point channels in $\operatorname{supp}g$, whose full first center moments, including parent resonance, were proved in [Shared child assembly](shared-child-assembly.md#actual-positive-rank-three-point-channel). Their constants depend on this fixed finite child space. The projection used here is the true physical child point projection.

## Consequence and remaining current

For $L_j\asymp R_j^\alpha$, $0\le\alpha<1$, equations (33) and (40) give squared center weight $R_j^{1-\alpha}$ on the observed coefficient. A noncompact but decaying child observation can also be stated. For every $\beta>1/2$, define

$$
w_\beta(x)=R^{-1/2}\{\log(2+R)\}^{-\beta}.
\tag{42}
$$

Apply (40) with a fixed child radius comparable to $2^k$ on all sufficiently distant center annuli, then restrict its output to the $k$th child shell. Multiplying by $(1+k)^{-2\beta}$ and summing gives a convergent series. In the complementary region $\rho\lesssim R$ the squared weight $\rho R^{-1}\{\log(2+R)\}^{-2\beta}$ is bounded. This proves

$$
\boxed{
\|\rho^{1/2}w_\beta G^\oplus\eta_{31}\|
+\|\rho^{1/2}w_\beta Gu\|
\le C_{\beta,E,R_0,g}\|\Psi\|,\qquad \beta>1/2.
}
\tag{43}
$$

No endpoint assertion at $\beta=1/2$ is made.

There is a physical extraction/synthesis consequence for each fixed $L$. The bounded positive map

$$
\mathcal O_{L,g}
=F_{31}^*[G\chi_L^2G]^\oplus F_{31}
\tag{44}
$$

satisfies

$$
\boxed{
\|\langle r\rangle^{1/2}\mathcal O_{L,g}\Psi\|
\le C_{E,R_0,g,L}\|\Psi\|.
}
\tag{45}
$$

Indeed $\zeta=\chi_LG^\oplus\eta_{31}$ has its center half-moment by (41). Applying $G\chi_L$ preserves that center moment, while (29) at $k=1/2$ supplies its child half-moment. Since the slow physical radius is bounded by $\rho+|x|$, the accepted gated weighted synthesis gives (45). This is a positive observed reconstruction, not a spectral projection of $H_4$.

Finally consider the linear child neck. The estimate (40) has only the constant weight $R_j/L_j$ when $L_j\asymp R_j$. In a direct moving-radius escape identity, the same loss appears explicitly. With $L(c)=\delta\rho$, an actual child localization $\kappa_L$, and a bounded center weight $w_T$, let

$$
Z_T=w_T\kappa_LA_{L(c)}\kappa_L.
\tag{46}
$$

Its child commutator contains the positive term and the genuine localization current:

$$
\begin{aligned}
i[h,Z_T]
={}&w_T\kappa_LG\chi_L^2G\kappa_L\\
&+w_T\bigl(i[h,\kappa_L]A_L\kappa_L
+\kappa_LA_Li[h,\kappa_L]\bigr).
\end{aligned}
\tag{47}
$$

The center commutator also differentiates $\kappa_L$ and $A_{L(c)}$; (15) gives the latter's size, rather than eliminating it. The complete source pairing contains $(D+q_\pm)Z_Tu$, and $\|A_L\|\lesssim L$. At $L\asymp\rho$, the global norm $\|\rho f\|$ in (18) alone does not bound that pairing uniformly in $T$. The local refinement (26) concerns a spatially observed source and does not remove either term in the second line of (47).

Accordingly the new endpoint proves a linear child sojourn bound and the actual partial moments (22), (33), (40), and (43). A full linearly growing deep-child propagation estimate, the child zero-energy and positive-threshold portions, and the complete SU(4) physical first moment remain separate unresolved steps.
