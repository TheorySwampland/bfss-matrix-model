# The shrinking-band resonant source map

Batch 77 continuation: [actual input reduction](stopped-resonant-input-reduction.md) pays the critical polarization complement and every fixed smooth high-stopped input. Different canonical products retain an exact marked transfer defect; the extra-weight endpoint remains open.

Batch 76 continuation: [actual wavelength escape](stopped-wavelength-escape.md) and [weighted Hardy estimates](point-weighted-hardy-escape.md) give the complete source $g=o(q)$ and actual joint shell/polarization concentration. The critical weight-one and extra-weight source below remain open. The separate [quadratic physical Ward resonance](point-quadratic-ward-resonance.md) has a double spectral zero, but is not identified with this canonical connection source.

## Result and scope

The canonical inverse near zero energy needs an extra center weight only in a shrinking positive stopped-energy band, and only in one simultaneous sixteen-charge polarization. This identifies a smaller quantitative target for the complete intrinsic connection.

Let $T_\alpha=S_\alpha+D_{z,\alpha}$ be a canonical product with at least one released center, $d_z>6$, $T_\alpha^2=H_s+H_z$, and $H_z=-\nu\Delta_z$, $\nu=1/2$. Suppose

$$
(T_\alpha-q\Gamma_\alpha^R)u=g_\alpha,
\qquad q\ge0,
\qquad \zeta=(R^2+|z|^2)^{1/2},\quad R\ge1.
\tag{1}
$$

The right matrices form the physical sixteen-charge Clifford module. For $0<\theta<1$, put

$$
P_{q,\theta}
=\mathbf1_{[(1-\theta)q^2,(1+\theta)q^2]}(H_s).
\tag{2}
$$

An explicit simultaneous-charge projection $\mathscr P$ and source map $\mathscr F$, defined below, give

$$
\boxed{
\|\zeta^a u\|
\le C_{d_z,a,\theta}
\left(
\|\zeta^{a+1}g\|_{\rm rms}
+q\|\zeta^{a+2}P_{q,\theta}\mathscr F(g)\|
\right),\qquad 0\le a\le1.
}
\tag{3}
$$

The constant is independent of $q$, $R$, the stopped spectrum and its multiplicities. The first term needs one source power. Only the indicated resonant part of the shrinking positive band needs the second power. At $q=0$ the second term is absent. In particular a stopped zero-mode atom never causes this extra-power loss.

For an actual first fixed-rank primitive accumulation $E_j=q_j^2\downarrow0$, retain a fixed complete physical forest, its compatible contraction $\Pi$, $K=I-\Pi$, and every original mixed connection. The new estimate implies a necessary nonvanishing condition

$$
\boxed{
\liminf_j\left[
\|\zeta J_{\rm f}K B\eta_j\|_{\rm rms}
+q_j\|\zeta^2P_{q_j,\theta}
\mathscr F(J_{\rm f}K B\eta_j)\|
\right]>0.
}
\tag{4}
$$

Here $J_{\rm f}$ selects free-center output rows only on the left, and the source side still contains the complete $\eta_j=F\Psi_j$. In the second term the stopped band has no point atoms at all for sufficiently large $j$; any contribution there belongs to continuous stopped spectrum. The half-position version forces the corresponding source combination to grow at least like $\sqrt{\ell_j}$, where $\ell_j$ is the actual Ward leakage.

The extra $q$-weighted source term cannot be removed using sixteen-charge compatibility or absence of a stopped atom alone. A forced canonical example below realizes its scale even with purely continuous stopped spectrum. It is not a parent BFSS eigenstate.

This is a seventy-fifth-batch forward derivation, pending independent review. The exact entry was reread in full. Accepted inputs are the [canonical threshold division](threshold-uniform-charge.md), [primitive Schwartz/source domain](stopped-primitive-moment-bootstrap.md), [actual compatible source and graph](stopped-compatible-escape-current.md), and [primitive point mass reduction](stopped-point-mass-reduction.md). No unchanged proof is independently re-audited. No external source, forum, partner unit or numerical research calculation is used. The original finite-mass question and fixed-rank near-zero exclusion remain open.

## The simultaneous resonant polarization

Use the spectral representation of $H_s$ and the Fourier representation of the free center. Write

$$
s=s(\lambda,k)=\sqrt{\lambda+\nu|k|^2},\qquad
T_\alpha(\lambda,k)=S_\alpha(\lambda)+D_\alpha(k).
\tag{5}
$$

For $s>0$, the normalized left charges $L_\alpha=T_\alpha/s$ are a Clifford representation. Let $\mathsf R_\alpha U=U\Gamma_\alpha$ denote the right involutions on coefficient matrices. The left and right actions commute, and both families anticommute at distinct labels. Therefore

$$
\mathsf K_\alpha=L_\alpha\mathsf R_\alpha,
\qquad \mathsf K_\alpha^*=\mathsf K_\alpha,
\qquad \mathsf K_\alpha^2=I,
\qquad [\mathsf K_\alpha,\mathsf K_\beta]=0.
\tag{6}
$$

The commuting product

$$
\boxed{
\mathscr P(\lambda,k)
=\prod_{\alpha=1}^{16}\frac{I+\mathsf K_\alpha(\lambda,k)}2
}
\tag{7}
$$

is the orthogonal projection onto the simultaneous intertwiner space $T_\alpha U=sU\Gamma_\alpha$ for all sixteen labels. For irreducible equal Clifford factors it has one intertwiner per left multiplicity; no finite bound on that multiplicity is needed. The free momentum origin at $s=0$ has zero Lebesgue measure, so assigning any value there defines the same operator on the canonical product space.

This projection is different from the physical compatible contraction $\Pi$. They are never identified or commuted through one another below.

Put $A_\alpha=T_\alpha-q\mathsf R_\alpha$ and let

$$
\mathscr N_q=\operatorname{av}_\alpha A_\alpha^2
=s^2+q^2-2qs\operatorname{av}_\alpha\mathsf K_\alpha.
\tag{8}
$$

On the joint sign sector with $m$ negative involutions, its eigenvalue is

$$
(s-q)^2+\frac{qs}{4}m.
\tag{9}
$$

Thus only the all-positive sector can resonate at $s=q$. On the complement,

$$
\boxed{
\mathscr N_q\ge\frac{(s+q)^2}{16}(I-\mathscr P).
}
\tag{10}
$$

Indeed $(s-q)^2+qs/4-(s+q)^2/16=15(s-q)^2/16\ge0$.

Define the complete resonant source by

$$
\boxed{
\mathscr F(g)=\mathscr P\operatorname{av}_\alpha
\mathsf R_\alpha g_\alpha.
}
\tag{11}
$$

Applying (11) to the exact equations (1) gives the scalar singular equation

$$
\boxed{(s-q)\mathscr P\widehat u=\widehat{\mathscr F(g)}.}
\tag{12}
$$

This identity keeps all source rows before averaging. It is not obtained by choosing one charge or projecting the original coefficient on the source side of a connection.

## Uniform one-power inverse off the resonant polarization

The complementary coefficient is recovered exactly, almost everywhere, by

$$
(I-\mathscr P)\widehat u
=(I-\mathscr P)\mathscr N_q^{-1}
\operatorname{av}_\alpha A_\alpha\widehat g_\alpha.
\tag{13}
$$

As an operator from the rms source tuple, its pointwise norm is at most $4/(s+q)$ by (10). The left charges are linear in $k$, and $|\partial_k^j(T_\alpha/s)|\le C_j s^{-j}$ for $j\ge1$. The latter bound uses $\|S_\alpha(\lambda)\|=\sqrt\lambda\le s$. Differentiating the finite product (7) and (13) therefore gives, for the complementary inverse multiplier $m_{q,\lambda}^{\perp}$,

$$
\|m_{q,\lambda}^{\perp}(k)\|\le\frac C{|k|},
\qquad
\|\nabla_km_{q,\lambda}^{\perp}(k)\|\le\frac C{|k|^2},
\tag{14}
$$

uniformly in $\lambda,q$. One may use $s\ge\sqrt\nu|k|$ in these estimates. The nonresonant inverse has no shell singularity.

The first two momentum Hardy levels give the endpoint maps $\dot H^1_k\to L^2_k$ and $\dot H^2_k\to\dot H^1_k$ for (14). Interpolation gives

$$
\|r^a(I-\mathscr P)u\|
\le C_{d_z,a}\|r^{a+1}g\|_{\rm rms},
\qquad 0\le a\le1.
\tag{15}
$$

The same argument controls the projection itself on the needed source Sobolev spaces. Its derivatives obey $|\partial_k^j\mathscr P|\le C_j|k|^{-j}$. Leibniz and iterated Hardy imply

$$
\|\mathscr P f\|_{\dot H^j_k}\le C_{d_z,j}\|f\|_{\dot H^j_k},
\qquad j=0,1,2,3,
\tag{16}
$$

because $d_z>6$. Interpolation supplies the fractional exponents between these integers. These bounds are uniform over stopped multiplicities and the right module, and justify every free-coordinate weight on $\mathscr F(g)$ used below.

## The extra source power occurs only near a positive stopped threshold

Let $f=\mathscr F(g)$ and $v=\mathscr P u$. Equation (12) has the same actual-solution interpretation as the accepted regularized quadratic division:

$$
\widehat v=S_{\lambda-q^2}\bigl[(s+q)\widehat f\bigr].
\tag{17}
$$

The single linear regularization $S_{\lambda-q^2}$ is applied to the complete numerator. Its separate pieces need not satisfy separate shell trace conditions. Since $f$ lies in $\operatorname{Ran}\mathscr P$, for any fixed charge label one has

$$
(s+q)f=
\bigl(\mathsf R_\alpha D_\alpha(k)
+\mathsf R_\alpha S_\alpha(\lambda)+q\bigr)f.
\tag{18}
$$

This reduces (17) to the same linear and constant numerator estimates already proved for canonical charge division, without differentiating an internal source.

On the threshold band in (2), $\|\mathsf R_\alpha S_\alpha+q\|\le C_\theta q$. The accepted uniform scalar and linear-numerator estimates therefore give

$$
\|r^a v_{\rm band}\|
\le C_{d_z,a,\theta}
\left(\|r^{a+1}f_{\rm band}\|
+q\|r^{a+2}f_{\rm band}\|\right).
\tag{19}
$$

On the closed complementary sector $\lambda\ge(1+\theta)q^2$, the inverse of $s-q$ and its first derivative have the uniform first-order bounds $C_\theta/|k|$ and $C_\theta/|k|^2$. This is because $s-q\ge c_\theta s$ there. Hardy gives the one-power map directly.

On the open complementary sector $0\le\lambda\le(1-\theta)q^2$, the shell radius is

$$
k_0=\sqrt{(q^2-\lambda)/\nu}\ge\sqrt{\theta/\nu}\,q.
\tag{20}
$$

Near that shell, scale $k=k_0\xi$. The constant numerator in (18) is $O(q)$ and hence $O_\theta(k_0)$. The regularized normal division at the unit sphere maps one source derivative to the quotient; scaling back cancels that factor $k_0$. The linear numerator has the same one-power bound. Away from the shell the ordinary inverse obeys the first-order Hardy bounds. Thus

$$
\|r^a v_{\rm off}\|
\le C_{d_z,a,\theta}\|r^{a+1}f_{\rm off}\|.
\tag{21}
$$

No lower bound on the distance of $\lambda$ from zero is used. In particular $\lambda=0$ is included in (21), uniformly as $q\downarrow0$.

Combining (15), (16), (19) and (21), and integrating the stopped spectral fibers, proves (3) for the homogeneous weights. Combining the cases $a$ and $0$ replaces $r$ by $\zeta=(R^2+r^2)^{1/2}$ without a constant depending on $R\ge1$. For example $R^ar\le\zeta^{a+1}$ and $R^ar^2\le\zeta^{a+2}$. The projections $P_{q,\theta}$ commute with these free-coordinate weights; they are not commuted with a source kernel.

At $q=0$ the resonant scalar inverse is simply $s^{-1}$, so both polarizations require only one source power. This is a uniform zero-energy canonical inverse statement, not a bounded inverse of the physical BFSS operator on its zero mode.

## Actual on-shell cancellation

For a primitive point state, all position weights of the complete canonical coefficient and source are finite by the preceding bootstrap. The Fourier quantities in (12) therefore have as many free-momentum derivatives as required for the following traces.

On every open stopped fiber $\lambda<q^2$, the actual $L^2$ equation forces

$$
\boxed{
\left.
\mathscr P(\lambda,k)\operatorname{av}_\alpha
\mathsf R_\alpha
\widehat{\bigl(e_\alpha-B_\alpha\eta\bigr)}(\lambda,k)
\right|_{\lambda+\nu|k|^2=q^2}=0.
}
\tag{22}
$$

The trace is in the direct-integral sense, keeping continuous and singular continuous stopped spectral measure. It is the one simultaneous resonant source component, rather than sixteen separately discarded pieces.

At an exact stopped atom $\lambda=q^2$, Schwartz free-coordinate regularity instead gives $f(k)=(\sqrt{q^2+\nu|k|^2}-q)v(k)$, so the resonant source has a quadratic zero at $k=0$. Mere $L^2$ solvability would not impose that pointwise condition in center dimension greater than four. For a primitive parent and a proper-child pattern the exact atom is absent, but fibers arbitrarily close to it remain relevant.

The zero trace in (22) is not the missing quantitative estimate. The inverse also samples how fast the source changes normal to the shell, and the band in (2) contains shells shrinking toward $k=0$. Individual Schwartz regularity permits those derivative norms to grow as $q\downarrow0$.

## A necessary actual connection source at a first accumulating rank

Suppose $N$ is the first rank at which positive point energies accumulate at zero. Pass to a sequence of distinct primitive energies $E_j=q_j^2\downarrow0$, as supplied by the preceding minimal-rank reduction. Normalize their finite Clifford multiplets in Hilbert--Schmidt norm. After taking a subsequence and changing right bases, their finite right module can be kept fixed. Every column lies in its actual physical eigenspace and is orthogonal to columns at the other energies.

Fix one complete forest and fixed smooth physical energy filters covering all these energies. Set

$$
\eta_j=F\Psi_j,\qquad
\Pi=Fa^2F^*,\qquad K=I-\Pi,
\qquad v_{\alpha,j}=J_{\rm f}K B_\alpha\eta_j.
\tag{23}
$$

The projection $J_{\rm f}$ selects the canonical rows with at least one released free center. It is used only on the output side. The entire coefficient $\eta_j$, including all other rows, remains on the source side of $B_\alpha$.

Local ellipticity and the exact eigenstate localization identity give local norm escape for this orthonormal bounded-energy sequence. The actual Gram defect has order $3/2$, so

$$
\|\eta_j\|\longrightarrow1.
\tag{24}
$$

The no-free rows are bounded unsplit cores at this fixed forest floor, and their norms tend to zero. Consequently $\|J_{\rm f}\eta_j\|\to1$. No conclusion about an individual free row is needed.

The genuine point error and tangent connection have the accepted orders

$$
E_\alpha b\in\mathcal R_{5/2},\qquad
\Pi B_\alpha Fb\in\mathcal R_{5/2}.
\tag{25}
$$

Hence for $0\le t<5/2$,

$$
\|\Omega^t e_j\|_{\rm rms}
+\|\Omega^t\Pi B\eta_j\|_{\rm rms}\longrightarrow0,
\tag{26}
$$

while at $t=5/2$ these norms are uniformly bounded. Indeed their bounds involve the physical negative moment $\|\rho^{t-5/2}\Psi_j\|$, which tends to zero by local escape when the exponent is negative. This argument concerns the actual ordered maps and does not require a commuting range projection.

Since $B\eta_j=\Pi B\eta_j+K B\eta_j$, apply (3) on the complete free-row sum, retaining $B$ before every row and spectral selection. The projection bound (16), (26), $\zeta\le\Omega$, and the factor $q_j$ in the second term show that, for $0\le a\le1/2$,

$$
\boxed{
\|\zeta^aJ_{\rm f}\eta_j\|
\le C_{N,a,\theta}
\left(
\|\zeta^{a+1}v_j\|_{\rm rms}
+q_j\|\zeta^{a+2}P_{q_j,\theta}\mathscr F(v_j)\|
\right)+o(1).
}
\tag{27}
$$

At the endpoint $a=1/2$, the errors with weight $5/2$ need only be bounded, because their prefactor $q_j$ tends to zero. At $a=0$, (24) proves (4).

The same inequality gives a stronger weighted necessary condition. The preceding fixed-rank Ward result gives $\ell_j\to\infty$ and $\langle r\rangle_j\asymp_N\ell_j$. Weighted Gram comparison at exponent $1/2$ changes this moment by only a bounded amount. On the actual output coefficient, the original stopping geometry compares total radius with free radius up to a fixed additive core radius. The bounded no-free rows contribute vanishing weighted mass. It follows that

$$
\|\zeta^{1/2}J_{\rm f}\eta_j\|\asymp_N\sqrt{\ell_j}.
\tag{28}
$$

Combining (27) and (28) gives

$$
\boxed{
\|\zeta^{3/2}J_{\rm f}K B\eta_j\|_{\rm rms}
+q_j\|\zeta^{5/2}P_{q_j,\theta}
\mathscr F(J_{\rm f}K B\eta_j)\|
\ge c_{N,\theta}\sqrt{\ell_j}-o(1).
}
\tag{29}
$$

Thus if the critical first term were $o(\sqrt{\ell_j})$, the second weighted connection source would have to grow at least as $\sqrt{\ell_j}/q_j$. Equations (27)--(29) are necessary conditions on actual parent eigenstates, not on freely prescribed canonical packets.

The term $K B\eta$ is the compatible-complement row of the full connection. Since $\Pi$ is a positive contraction rather than an orthogonal projection, no orthogonal decomposition is asserted by that terminology. Its role follows from the exact split and the strong tangent order in (25).

## The remaining shrinking band is continuous

At the first accumulating rank, every proper child rank has either empty positive point spectrum or a positive lower bound for that spectrum. Taking the minimum over the finitely many proper ranks gives $\delta_N>0$. The point spectrum of a canonical stopped product consists of sums of actual child point energies; a continuous factor contributes no singleton sum-energy atom. Therefore every proper stopped pattern has no positive point atom below $\delta_N$.

For sufficiently large $j$, $(1+\theta)q_j^2<\delta_N$, while the lower endpoint of the band is strictly positive. Consequently

$$
\boxed{
P_{q_j,\theta}(H_s)P_{\rm pp}(H_s)=0
}
\tag{30}
$$

on every free row. Rank-one zero leaves are excluded by the positive lower endpoint as well. The second term in (29) therefore has the exact order

$$
\zeta^{5/2}P_{q_j,\theta}(H_s)P_{\rm c}(H_s)
\mathscr P\operatorname{av}_\alpha\mathsf R_\alpha
J_{\rm f}K B_\alpha\eta_j.
\tag{31}
$$

Here $P_{\rm c}=I-P_{\rm pp}$ includes singular continuous spectrum. The two stopped spectral projections commute with $\mathscr P$ because it is decomposable in $H_s$. Neither is commuted through $B_\alpha$, $K$ or the actual coefficient. Formula (31) is the smaller unresolved on-shell source map selected by the new estimate.

## Sharpness of the remaining source power

Sixteen-charge compatibility does not remove the second term in (3). Consider a canonical product with an internal positive Clifford multiplet at energy $q^2$, including the required free fermion module. Choose an intertwiner $v_0$ at $k=0$ and put

$$
w(k)=\mathscr P(q^2,k)v_0,
\qquad
\widehat u_R(k)=c_RR^{d_z/2}\phi(Rk)w(k),
\tag{32}
$$

where $\phi\in C_c^\infty$ is nonzero and $c_R$ normalizes the vector. The projector is smooth near $k=0$ at this positive internal energy. For $qR\to\infty$, $c_R$ stays bounded above and below, and the packet is Schwartz in the free coordinate.

Its complete sixteen sources are exactly

$$
\widehat g_{\alpha,R}(k)
=\bigl(\sqrt{q^2+\nu|k|^2}-q\bigr)
\widehat u_R(k)\Gamma_\alpha.
\tag{33}
$$

On the momentum scale $|k|\asymp R^{-1}$, the scalar factor is of order $(qR^2)^{-1}$. Rescaling the free Fourier Sobolev norms gives

$$
\|r^a u_R\|\asymp R^a,\qquad
\|r^{a+1}g_R\|_{\rm rms}\asymp\frac{R^{a-1}}q,
\qquad
q\|r^{a+2}\mathscr F(g_R)\|\asymp R^a.
\tag{34}
$$

The first source term is smaller than the solution by $1/(qR)$, while the second has its full scale. The source already lies in the simultaneous resonant component; taking all sixteen equations does not create an additional cancellation.

Absence of a stopped atom is not sufficient either. Replace the internal atom by a direct integral of Clifford modules with $H_s=\lambda$ on Lebesgue measure, and localize $\lambda=q^2+R^{-2}\tau$ with $\tau$ in a fixed compact positive interval. Use the same smooth intertwiner projector in $(\lambda,k)$. After normalizing the internal band, $s-q$ remains of order $(qR^2)^{-1}$, and all free-coordinate estimates in (34) are unchanged. The internal Hamiltonian now has purely continuous spectrum. This is a canonical product-algebra example; it does not identify its chosen source with an actual BFSS parent connection.

The examples explain why Schwartz source domain, the zero trace (22), and removal of child point atoms do not themselves give a uniform first-power inverse. Uniform control must use additional structure of the actual ordered map (31), or a sufficiently small critical complement source in the first term of (29).

## Remaining step

The unresolved connection has been narrowed in two ways. Its strong compatible part is negligible on the actual accumulating sequence, leaving $J_{\rm f}K B\eta$. Within that row, the extra-weight loss occurs only after the simultaneous Clifford average and projection, in a shrinking positive continuous stopped band. Zero child atoms and nonresonant polarizations require only one source power.

Neither remaining quantity has an adequate uniform bound here. The critical one-power complement term can stay nonzero while its unweighted norm vanishes. The resonant band term can diverge at the rate permitted by (29), despite each primitive eigenstate having every polynomial moment. No completeness, absorption margin or block separation is inferred from the previously proved angular cutoff $V_B/r^4\le A/N$.

The original connection $B_{{\rm aux},\alpha}+HB_{0,\alpha}H^*$ and the full source-side coefficient have been preserved throughout. The new selective inverse, actual source lower bound and continuous resonant source map are forward progress; they do not yet exclude primitive near-zero accumulation or decide the finite-mass existence question.
