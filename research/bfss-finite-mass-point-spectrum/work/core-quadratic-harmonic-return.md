# Harmonic return and curvature observation at the mass scale

This batch closes a component of the actual harmonic return and a separate physical observation at the mass scale. On a fully buffered original row, the physical kinetic estimate controls the complete source before any ordinary slow spectral filter. Combined with the accepted native reciprocity estimate, it controls the deficiency metric without assuming a small charge-graph slope. The resulting normalized ordinary Hilbert coefficient preserves the original norm at low energy. Its ordinary charge domain and energy comparison remain open.

The second result is a complete scalar row for the part of the actual quadratic threshold distribution with gap comparable to $a^2$. At the critical scale $a\asymp N^{-1/3}$, it retains the original input form with coefficient one and adds a finite constant times the mass scale. Its low-curvature threshold output has small original Gram and can be deleted; its full physical fallback is retained. This does not identify the scalar outputs with canonical child Hamiltonians or bound the occupation of the small-gap fallback.

This is a batch-70 derivation, pending independent review. The [actual occupation and harmonic quotient](core-quadratic-wide-normal-capture.md) are accepted inputs. The new mass-scale row is given first; the full-source deficiency and normalized symmetric return are developed below. All ordinary physical factors, inherited centers, fermion components and native boundaries remain present.

## Original source and actual variable

Let H be the actual nonnegative physical Hamiltonian, q its native closed form with kinetic normalization $h^2\|\nabla u\|^2/2$, and

$$
h=(N^2-1)^{-1},\qquad
\mathfrak m=hN^{-4/3},\qquad
\Pi_E=\mathbf1_{[0,E\mathfrak m]}(H),\qquad
a\asymp N^{-1/3}.
\tag{1}
$$

E and all comparison constants in (1) are fixed. In particular $h^2a^{-2}\asymp\mathfrak m$.

Use a fixed compact annulus $0<x_-<|y|<x_+$. Put

$$
x=|y|,\quad \omega=y/x,\quad Q=\sum_i\omega_i^2,\quad
\rho=\|Q\|^{1/2},\quad
\kappa=\left(\sum_{i<j}
 \|[\omega_i,\omega_j]\|_{\rm HS}^2\right)^{1/2}.
\tag{2}
$$

Choose an actual real scalar $0\le\zeta=b\vartheta\le1$, where $\vartheta(x)$ is an annular cutoff and b is a smooth angle shell cutoff supported in $\rho\le C_\rho a$. A lower shell bound may also be imposed. Choose these cutoffs with $|\nabla\zeta|\le C(1+a^{-1})$. Keep their ordinary complementary outputs. Such an angle partition has total derivative column $O(1+a^{-2})$; if it is already present, it is not paid a second time.

Fix $I=[t_0,t_1]$ with $t_0\asymp\Delta:=t_1-t_0\asymp a^2$, $d\mu=dt/\Delta$, and a fixed profile $0\le\xi\le1$ on I. Keep the same rank band as the original observation, $k_0\asymp k_1\asymp a^{-2}$ and $k_1=o(N)$. The actual variables are

$$
P_t=\mathbf1_{(t,\infty)}(Q),\qquad k_t=\operatorname{rank}P_t,
\qquad d_t=\operatorname{dist}(t,\operatorname{spec}Q),
$$

$$
(z_t)_i=P_ty_i(I-P_t)+(I-P_t)y_iP_t,\qquad
r_t=\left(\sum_i\|(z_t)_i\|_{\rm HS}^2\right)^{1/2}.
$$

Thus $z_t$ includes both Hermitian off-diagonal blocks and uses the physical coordinate y, while Q uses the normalized coordinate $\omega$. Select the larger gap width

$$
\delta_L=c_La^2,
\tag{3}
$$

with fixed $c_L>0$ small relative to $t_0/a^2$. Let $\psi$ be smooth, nondecreasing, zero on $( -\infty,1]$, and one on $[2,\infty)$. Set

$$
F_t=\xi(t)\mathbf1_{\{k_0\le k_t\le k_1\}}
             \psi(d_t/\delta_L),\qquad
S=\int_I F_t^2d\mu(t),\qquad
G_L=\zeta^2S.
\tag{4}
$$

Thus $0\le S\le1$. If the smaller-gap batch 69 Gram uses the same profile, rank band and monotone gap function, then $G_L\le G$. No positive lower bound on either original Gram is assumed.

## Exact threshold and curvature row

Fix $0<\sigma<1/4$. Let $\Theta$ be a smooth angle equal to zero below one and $\pi/2$ above two. Define

$$
g_t=\sin\Theta(S/\sigma)\frac{F_t}{\sqrt S},\qquad
g_0=\cos\Theta(S/\sigma),
\tag{5}
$$

with $g_t=0$ at $S=0$. The division is harmless because its numerator is identically zero on $S\le\sigma$.

For a second fixed parameter $0<\eta\le\eta_1$, put

$$
C_\eta=\sin\Theta(\kappa/(\eta a^2)),\qquad
L_\eta=\cos\Theta(\kappa/(\eta a^2)).
\tag{6}
$$

The complete new row on the ordinary input $\zeta u$ is

$$
\mathcal R_0u=g_0\zeta u,\qquad
\mathcal R_{+,t}u=C_\eta g_t\zeta u,\qquad
\mathcal R_{-,t}u=L_\eta g_t\zeta u.
\tag{7}
$$

Every output belongs to the original physical module. The fallback $\mathcal R_0$ is supported in $S\le2\sigma$; it is not deleted. The plus output is supported in actual curvature $\kappa>\eta a^2$. The exact Gram identity is

$$
\|\mathcal R_0u\|^2+
 \int_I\bigl(\|\mathcal R_{+,t}u\|^2+
             \|\mathcal R_{-,t}u\|^2\bigr)d\mu(t)
=\|\zeta u\|^2.
\tag{8}
$$

Rank changes occur only at $d_t=0$, inside the whole zero plateau of $\psi(d_t/\delta_L)$. Thus there is no rank derivative. Ordered eigenvalue weak derivatives satisfy $|\nabla_y\lambda_j(Q)|\le2\sqrt{\lambda_j(Q)}/x$. On the gap transition the relevant eigenvalue is $O(a^2)$, whence

$$
\int_I|\nabla F_t|^2d\mu(t)\le C a^{-2},\qquad
|\nabla g_0|^2+\int_I|\nabla g_t|^2d\mu(t)
\le C\sigma^{-1}a^{-2}.
\tag{9}
$$

The second inequality follows from $\int|\nabla(F_t/\sqrt S)|^2=D_F/S-|\nabla S|^2/(4S^2)$ and $|\nabla S|^2\le4SD_F$. On the shell, $|\nabla\kappa|\le C\rho/x\le Ca$, so the complete curvature angle has derivative bounded by $C\eta^{-1}a^{-1}$.

After multiplication by $\zeta$, these are bounded invariant Lipschitz multipliers on the original physical form domain. They preserve the Gauss condition and the native Dirichlet boundary. This follows on the compact physical core and then by the closed-form multiplier rule. No self-adjoint operator on a new fiber is introduced.

## Full physical form budget

The scalar sine--cosine cross terms cancel exactly. Applying scalar IMS to (7) gives

$$
\boxed{\begin{aligned}
q[\mathcal R_0u]+\int_I
 \bigl(q[\mathcal R_{+,t}u]+q[\mathcal R_{-,t}u]\bigr)d\mu(t)
\le q[\zeta u]
 +C h^2a^{-2}(\sigma^{-1}+\eta^{-2})\|\zeta u\|^2.
\end{aligned}}
\tag{10}
$$

The kinetic coefficient on the input q is exactly one. Every matrix and fermion potential is included. Together with the retained shell and annular complements, a fresh construction therefore has total form

$$
q[u]+C h^2a^{-2}(1+\sigma^{-1}+\eta^{-2})\|u\|^2
=q[u]+C(\sigma,\eta)\mathfrak m\|u\|^2
\tag{11}
$$

at (1). The equality on the right means comparability with fixed critical-scale constants. This is a finite mass-order addition, not a vanishing mass coefficient.

## Small original Gram of the low-curvature row

On the active support of $F_t$, the actual Q spectra on its high and low subspaces are separated by $2\delta_L$. In an eigenbasis of Q, the rectangular Sylvester estimate and $[Q,\omega_i]=\sum_j\{\omega_j,[\omega_j,\omega_i]\}$ give

$$
r_t\le C\frac{x\rho\kappa}{\delta_L}
\le C_L\frac{\kappa}{a}.
\tag{12}
$$

This is an actual-tuple identity estimate; no background inverse, commuting approximation or fast vacuum is used. On the support of $L_\eta$, (12) gives $r_t\le2C_L\eta a$. Choose $R_\eta=4C_L\eta a$. Then the normal cutoff of the batch 69 row equals one there, because that cutoff is one for $r_t\le R_\eta/2$.

Let $A_{R_\eta}^{(\delta_L)}$ denote the exact original annular row from [the preceding actual occupation note](core-quadratic-wide-normal-capture.md), equation (4), with gap width $\delta_L$, the same $\xi$, the same rank band, and normal radius $R_\eta$. Since the coefficient in (5) is at most $\sigma^{-1/2}$ wherever nonzero, there is a pointwise Gram inequality

$$
\int_I\zeta^2 L_\eta^2g_t^2d\mu(t)
\le\sigma^{-1}\zeta^2 L_\eta^2 S
\le\sigma^{-1}A_{R_\eta}^{(\delta_L)}.
\tag{13}
$$

The actual original-source estimate from equation (19) of that note applies for this larger gap as well:

$$
\Pi_E A_R^{(\delta_L)}\Pi_E
\le C_E\left[\frac{R^2}{h^2d_0^2}
 +\frac1{d_0}\left(\frac1{t_0\Delta}+1+\frac{R^2}{\delta_L}\right)
 \right]\Pi_E,\qquad d_0=16k_0(N-k_1).
\tag{14}
$$

Here $d_0\asymp Na^{-2}$, $t_0\Delta\asymp a^4$, and $R_\eta\asymp\eta a$. At the critical scale (1), (13)--(14) give

$$
\boxed{\quad
\Pi_E\left(\int_I\mathcal R_{-,t}^*\mathcal R_{-,t}d\mu(t)\right)\Pi_E
\le \frac{C_E}{\sigma}
       \left(\eta^2+N^{-1/3}\right)\Pi_E.
\quad}
\tag{15}
$$

This uses the original $\Pi_E$ in (14). It never assigns a Rayleigh bound to any individual scalar output in (7).

## Deletion, accepted Gram and fallback

Retain the row $\mathcal R_{\rm keep}=(\mathcal R_0,(\mathcal R_{+,t})_t)$, together with all preexisting ordinary complements. Equations (8), (15) give

$$
0\le\Pi_E\left(I-\mathcal R_{\rm keep}^*\mathcal R_{\rm keep}\right)\Pi_E
\le\frac{C_E}{\sigma}(\eta^2+N^{-1/3})\Pi_E,
\tag{16}
$$

where I includes those complements. If only the $\zeta$ output is under discussion, replace I by multiplication by $\zeta^2$. Nonnegativity of the actual H permits deletion of the minus outputs from the left side of (10). Thus the kept row still satisfies the mass-order form bound (11).

The amount specifically transferred to high curvature remains conditional on the actual accepted Gram. Pointwise $S\le2\sigma+\sin^2\Theta(S/\sigma)$, so

$$
\Pi_E\left(\int_I\mathcal R_{+,t}^*\mathcal R_{+,t}d\mu(t)\right)\Pi_E
\ge\Pi_EG_L\Pi_E
-\left[2\sigma+\frac{C_E}{\sigma}(\eta^2+N^{-1/3})\right]\Pi_E.
\tag{17}
$$

For each fixed desired Gram tolerance $\tau>0$, choose $\sigma$ sufficiently small and then $\eta^2\ll\tau\sigma$, followed by N sufficiently large. Equations (16)--(17) give that tolerance with a finite mass constant depending on $\tau$, uniformly in N. Choosing a vanishing tolerance as N grows is allowed for the Gram statement, but the form constant in (11) then need not stay bounded.

The ordinary fallback is supported where $S\le2\sigma$. It includes insufficient large-gap threshold measure, rank complements as arranged by the preceding row, and the unresolved small-gap part of the batch 69 observation. No occupation bound for this fallback is claimed. In particular, the proof does not replace the accepted $a^4$-gap branch by a broad geometric class and then assume that class is occupied.

The new closed statement is the actual large-gap row (7), its complete original form budget (10)--(11), its original-spectral deletion estimate (15), and its conditional positive transfer (17). A canonical ordinary child-form identification and control of the retained small-gap fallback remain separate tasks. No small-gap occupation or translated-heat premise is used for this scalar row.

## Actual physical source

In the remainder of the note write $m=\mathfrak m$. Use the original closed symmetric physical charge $D$, cut-vacuum isometry $J$, $P=JJ^*$, $Q_c=I-P$, minimal complementary domain $\mathcal V$, and

$$
C=Q_cD|_{\mathcal V},\qquad K=C^\dagger,\qquad
\Pi=P_{\operatorname{Ran}C},\qquad
\|Cv\|\ge\gamma_C\|v\|.
\tag{18}
$$

All of these are the actual operators and original domains. In particular the gap in (18) is an input about this $C$, not about a frozen oscillator.

Let $\psi$ be an original physical form vector in a buffered native patch, and put

$$
f=J^*\psi,\qquad B=Q_cDJ,\qquad Bf=Q_cD(P\psi).
\tag{19}
$$

The source in (19) is the complete $B_0+b$. It includes its differential metric column and every Gauss, density, Spin, shear and potential term.

On a fixed physical radius ball $|y|\le R_0$, the BFSS form has

$$
q[\psi]\ge c h^2\|\nabla_y\psi\|^2
 -C\lambda N^{3/2}R_0\|\psi\|^2.
\tag{20}
$$

This follows by retaining the positive quartic potential and bounding the complete Yukawa operator. In the normalization $h=(N^2-1)^{-1}$, $s^2=(N^2-1)/N$, $\lambda=hs$, the factor $\lambda N^{3/2}$ is uniformly bounded. Thus

$$
h\|\nabla_y\psi\|
\le C_{R_0}\bigl(q[\psi]^{1/2}+\|\psi\|\bigr).
\tag{21}
$$

No separate child-singlet condition is used.

In the actual flattened native coordinates, write

$$
\Lambda_b=\left(\sum_a\|\partial_{b_a}J\|_{\mathrm{fiber}}^2\right)^{1/2},
\qquad
\Lambda_z=\left(\sum_j\|\partial_{z_j}J\|_{\mathrm{fiber}}^2\right)^{1/2},
\tag{22}
$$

with a supremum over the fixed slow patch understood. Include the actual normal-frame transport in these derivatives, or retain its explicit first-jet bound in the coordinate constant. Differentiating

$$
(P\psi)(b,z)=J(b,z)\int J(b,z')^*\psi(b,z')\,dz'
\tag{23}
$$

gives

$$
\|\nabla_bP\psi\|
\le\|\nabla_b\psi\|+2\Lambda_b\|\psi\|,
\qquad
\|\nabla_zP\psi\|\le\Lambda_z\|\psi\|.
\tag{24}
$$

The actual coordinate, density and Spin transformations have their original coefficient bounds. Combining (21), (24), the first-order expression for $D$, and the bounded-radius upper bound on its potential gives

$$
\boxed{\qquad
\|Bf\|\le \|DP\psi\|
\le C_1 q[\psi]^{1/2}+C_0\|\psi\|.
\qquad}
\tag{25}
$$

Here $C_1,C_0$ depend on the actual coordinate bounds, their first jets, the fixed physical radius, $s$, and $h(\Lambda_b+\Lambda_z)$. They are polynomial whenever those specified geometric and vacuum-jet bounds are polynomial. The physical quartic contribution is bounded above by $Cs^2R_0^4$; the Yukawa contribution has the bound used in (20). Thus no hidden exponential loss enters through the physical potential.

The graph-domain statement in (25) follows first on the actual projected compact core, then by its original closure. This buffered source class also has $(I-P)\psi\in\mathcal V$: both the original core vector and its projected vector have the prescribed interior support and can be approximated in the original minimal domain. Thus the later identity $L\psi=LJ(J^*\psi)$ uses the original admissible complementary variation. The cut vacuum preserves the physical residual Gauss constraint, and the buffered fast support remains inside the original boundary. Formula (25) uses the physical form of $\psi$, rather than an assumed bound for $\|Sf\|$.

## Normalized cut vacuum

An exponentially small unnormalized Gaussian mass does not by itself cause an exponential loss in the slow derivative in (22). In an actual fixed normal trivialization, write

$$
J(b,z)=Z(b)^{-1/2}\chi(z)\,
U(b,z)
\exp\!\left[-\frac{z^{\mathsf T}(A(b)+iF(b))z}{2\varepsilon}\right]
\phi(b),
\tag{26}
$$

where $A>0$, $U$ is unitary, $\phi$ is the normalized full fast fermion state in its prescribed phase, and $\chi$ is independent of $b$. A determinant prefactor in the uncut Gaussian cancels from this normalized expression. The normal cutoff is contained in $|z|\le R$, and

$$
Z(b)=\int\chi(z)^2e^{-z^{\mathsf T}A(b)z/\varepsilon}\,dz.
\tag{27}
$$

Let $\nu_b$ be the normalized measure in (27). Differentiation in an actual slow direction gives the centered real quadratic factor

$$
-\frac1{2\varepsilon}
\left(z^{\mathsf T}(\partial_bA)z
-\mathbb E_{\nu_b}[z^{\mathsf T}(\partial_bA)z]\right).
\tag{28}
$$

The phase quadratic contributes $-i z^{\mathsf T}(\partial_bF)z/(2\varepsilon)$. Consequently

$$
\Lambda_b\le
\frac{CR^2}{\varepsilon}
\left[
\left(\sum_a\|\partial_{b_a}A\|^2\right)^{1/2}
+\left(\sum_a\|\partial_{b_a}F\|^2\right)^{1/2}
\right]
+\Lambda_{U,b}+\Lambda_\phi.
\tag{29}
$$

There is no factor $Z^{-1/2}$ in this bound. Every phase and fermion jet is retained in $\Lambda_\phi$.

For an arbitrary previously fixed smooth cutoff, its actual fast graph norm $\Lambda_z$ must remain explicit. A polynomial estimate for that norm does not follow just from smoothness. The following concrete native-admissible cutoff supplies such an estimate when it is chosen as part of the construction:

$$
\chi_R(z)=\left(1-\frac{|z|^2}{R^2}\right)_+^p,\qquad p\ge2.
\tag{30}
$$

It is $C^1$, belongs to the required first-order native domain, and is supported strictly inside the larger fast collar. Higher fixed $p$ supplies any specified finite differentiability order. If this replaces a different vacuum cutoff, the actual $P,C,K$ change, and their gap must be established for the new choice; an old gap is not transferred automatically.

Let $d$ be the real normal dimension. Conditional on a direction $\omega$, $t=|z|^2/R^2$ under (27) has density proportional to

$$
t^{\alpha-1}(1-t)^{2p}e^{-a_\omega t},
\qquad
\alpha=d/2,\qquad a_\omega\ge0.
\tag{31}
$$

The function $t/(1-t)^2$ is increasing. Tilting by the decreasing function $e^{-a_\omega t}$ can only lower its expectation. The unweighted beta integral is

$$
\mathbb E\frac{t}{(1-t)^2}
\le\frac{\alpha(\alpha+2p)}{2p(2p-1)}.
\tag{32}
$$

This follows either by evaluating the two beta integrals or by applying the nonpositive covariance of an increasing and a decreasing function. The bound holds for every angle, hence for their actual positive mixture. Since $|\nabla\chi_R|^2/\chi_R^2=4p^2t/[R^2(1-t)^2]$,

$$
\frac{\|\nabla\chi_R\,e^{-z^{\mathsf T}Az/(2\varepsilon)}\|}
     {\|\chi_R e^{-z^{\mathsf T}Az/(2\varepsilon)}\|}
\le C_p(d+p)/R.
\tag{33}
$$

The complete normalized fast derivative therefore obeys

$$
\boxed{\qquad
\Lambda_z\le C_p(d+p)/R
+\frac{R}{\varepsilon}(\|A\|+\|F\|)
+\Lambda_{U,z}.
\qquad}
\tag{34}
$$

Equations (29), (34) remain polynomial even when the cut Gaussian mass in (27) is exponentially small. They make the vacuum-jet input in (25) explicit.

## Actual deficiency on the original row

Keep the full product buffer required by the accepted native reciprocity theorem. Suppose the source in (19) is supported in an interior slow-and-fast set $U_0$, and the original larger native patch admits the invariant product layers commuting with $P$. Let $b_{\mathrm{buf}}$ be their available thickness and $v_D$ the actual principal-symbol bound in those coordinates. Set

$$
\mathcal A=\frac{\gamma_C b_{\mathrm{buf}}}{h v_D}.
\tag{35}
$$

The [accepted shifted-cokernel and reciprocity result](core-quadratic-covariant-return.md) gives

$$
\|(K-K^*)F\|
\le \frac{C}{\gamma_C}e^{-c\mathcal A}\|F\|,
\qquad \operatorname{supp}F\subset U_0.
\tag{36}
$$

Since $K^*$ takes values in $\operatorname{Ran}C$, the actual deficiency $d_f=(I-\Pi)KBf$ satisfies

$$
\boxed{\qquad
\|d_f\|
\le b_1 q[\psi]^{1/2}+b_0\|\psi\|,
\quad
b_j=\frac{C C_j}{\gamma_C}e^{-c\mathcal A}
\quad(j=0,1).
\qquad}
\tag{37}
$$

This is the new complete-source application of native reciprocity. It does not assume $f$ lies in an ordinary slow spectral window and does not require $\|KB\|$ to be small. If the constants in (25) and $\gamma_C^{-1}$ are polynomial and $\mathcal A$ dominates their logarithms, both errors are small.

The support is preserved in the step needed here: for the accepted harmonic extension $u=L\psi$, one has $J^*u=J^*\psi=f$. The full $Bf$ remains supported in the chosen product buffer, because differentiation and $Q_c$-projection add only the prescribed cut-vacuum support.

A harmonic spectral filter generally changes the slow support. It cannot be inserted before (37) without a separate buffered-source argument. Nor may one discard the slow buffer merely because a scalar normal cutoff commutes with $P$: if the original first-order operator is minimal Dirichlet in the slow variables, a vector in $\ker C^*$ need not satisfy that slow boundary condition, and a normal cutoff does not restore it. The present proof retains the original full product layers.

## Original Gram of the normalized coefficient

Write the accepted actual quotient quantities as

$$
Z=J^*DK|_{\operatorname{Ran}C},\qquad
M=I+ZZ^*,\qquad
T=A_0-J^*DKB,\qquad
c_f=(I-\Pi)Bf.
\tag{38}
$$

For $u=L\psi=LJf$, the accepted energy identity is

$$
q_{\mathcal G}[u]=\|M^{-1/2}Tf\|^2+\|c_f\|^2\le q[\psi].
\tag{39}
$$

Let $\gamma_A$ be the actual gap of $D|_{\mathcal V}$, so $\gamma_A\ge\gamma_C$. The accepted norm comparison and $\|\psi-u\|\le\gamma_A^{-1}q[\psi]^{1/2}$, combined with (37), give the actual ordinary Hilbert coefficient

$$
g=M^{1/2}J^*\psi
\tag{40}
$$

the two-sided bound

$$
\boxed{\begin{aligned}
\|g\|&\le\|\psi\|+c_\gamma\,q[\psi]^{1/2},\\
\|g\|&\ge(1-b_0)\|\psi\|-(c_\gamma+b_1)q[\psi]^{1/2},\\
c_\gamma&=\gamma_A^{-1}+\sqrt2\,\gamma_C^{-1}.
\end{aligned}}
\tag{41}
$$

All ordinary factors and their residual Gauss constraint are retained. Equation (41) is a norm statement. It does not establish $g\in\operatorname{Dom}S$.

Here is an actual contraction on the original physical spectral input. Let $\Pi_E$ be the original physical mass projection, and let $\mathcal R$ be a complete buffered physical row with exact Gram $A_{\mathcal R}=\mathcal R^*\mathcal R\le I$. Suppose its true total localized form, including paid scalar localization terms, obeys

$$
\int q_\ell[\mathcal R_\ell v]\,d\ell
\le E' m\|v\|^2,\qquad v\in\operatorname{Ran}\Pi_E.
\tag{42}
$$

Use uniform $c_\gamma,b_0,b_1$, or their valid maxima over the active labels. Ordinary fallback components may be retained unchanged. Let $\mathcal G_{\mathrm{coef}}\mathcal R$ denote the direct row (40), and set

$$
\epsilon_+=c_\gamma\sqrt{E'm},\qquad
\epsilon_-=b_0+(c_\gamma+b_1)\sqrt{E'm},\qquad
\mathcal O=(1+\epsilon_+)^{-1}\mathcal G_{\mathrm{coef}}\mathcal R\Pi_E.
\tag{43}
$$

Minkowski's inequality applied to (41), with the actual total form (42), proves

$$
\|\mathcal O\|\le1,\qquad
\boxed{\quad
0\le\Pi_E-\mathcal O^*\mathcal O
\le\Pi_E(I-A_{\mathcal R})\Pi_E+2(\epsilon_++\epsilon_-)\Pi_E.
\quad}
\tag{44}
$$

For the lower norm estimate, (41) gives $\|\mathcal G_{\mathrm{coef}}\mathcal R v\| \ge\|\mathcal Rv\|-\epsilon_-\|v\|$. The resulting squared-norm loss is at most $2\epsilon_-\|v\|^2$; the scalar rescaling costs at most $2\epsilon_+\|v\|^2$.

The projection in (43) is the actual original physical projection. Without it, or without restriction to a source subspace with the verified total form bound (42), (41) does not make this an ambient $L^2$ contraction. No individual row packet is assigned its own Rayleigh ceiling.

Thus the norm/deficiency part of the harmonic route can be closed on an actual buffered mass row when $m/\gamma_C^2\to0$ and the native boundary action dominates the polynomial source constants. Its normalized ordinary energy comparison has not been proved by this argument.

## Symmetric return and metric derivative

There is an additional exact physical identity relevant to that remaining comparison. It must be stated as a form identity, since $K^*Bf$ need not lie in the original domain of $D$.

On $\mathcal D_J=\{f:Jf\in\operatorname{Dom}D\}$, let $\mathfrak t(f,g)=\langle f,Tg\rangle$. Symmetry of the original $D,C$, together with $K-K^*=(I-\Pi)K-K^*(I-\Pi)$, gives

$$
\boxed{\quad
\mathfrak t(f,g)-\overline{\mathfrak t(g,f)}
=\langle d_f,c_g\rangle-\langle c_f,d_g\rangle.
\quad}
\tag{45}
$$

Indeed the difference is $\langle Bf,(K^*-K)Bg\rangle$, and only the actual cokernel components survive. This does not assert that an operator adjoint $T^*$ is defined on all of $\mathcal D_J$.

Let $\mathfrak t_{\mathrm{sym}}$ be the symmetric part of this form. On a common comparison core where every displayed product with the full ordinary charge $S$ is defined, its normalized difference from $S$ has the algebraic decomposition

$$
\begin{aligned}
M^{-1/2}\mathfrak t_{\mathrm{sym}}M^{-1/2}-S
={}&M^{-1/2}
\left(\mathfrak t_{\mathrm{sym}}-\tfrac12\{M,S\}\right)M^{-1/2}\\
&+\tfrac12M^{-1/2}
[M^{1/2},[M^{1/2},S]]M^{-1/2}.
\end{aligned}
\tag{46}
$$

Products involving a form in (46) mean its pullback on the indicated test vectors. The identity follows from

$$
MS+SM-2M^{1/2}SM^{1/2}
=[M^{1/2},[M^{1/2},S]].
\tag{47}
$$

In particular, a large first logarithmic derivative of a scalar metric is not automatically an independent loss. If the actual $M$ were scalar multiplication by a positive smooth function, the canonical first-order $S$ would have $[M^{1/2},S]$ equal to Clifford multiplication by its derivative, and the second commutator in (46) would vanish exactly, regardless of the size of $M$.

The actual $M=I+ZZ^*$ contains the full native inverse and is generally nonlocal. It has not been proved to be scalar multiplication or to satisfy a sufficiently small double-commutator estimate. Thus (46) removes an unnecessarily strong first-commutator interpretation of the obstruction, but it does not establish the ordinary comparison.

## Remaining physical problem

The closed new component is (25), its explicit normalized-cut realization (29), (34), the actual deficiency bound (37), and the original physical Gram construction (43)–(44). The actual native gap, geometric coefficient bounds, and full product buffer remain their stated inputs. No new critical complementary gap is claimed.

The remaining canonical-charge problem is to bound the normalized symmetric returned form and the actual double commutator in (46), with ordinary graph-domain membership. The radial finite-pair stable-rank dilution does not yet supply such a bound: it controls a bank built with $E'^\dagger$, whereas $M$ and $T$ above contain the complete actual $K$, its moving-domain geometry and its native boundary. No frozen inverse, toy operator, or conditional redefinition of the target has been used to declare that gap closed.

## Seventy-first-batch continuation

The seventy-first batch supplies an explicit buffered ordinary-domain realization of the nonlocal harmonic coefficient, with exponentially small additional original Gram loss. It also deletes an actual low-rank part of the critical fallback using full-Fock native heat and captures low quadratic trace on the retained branch. Ordinary energy comparison and the distributed-trace remainder remain. See [canonical comparison](core-quadratic-canonical-comparison.md).
