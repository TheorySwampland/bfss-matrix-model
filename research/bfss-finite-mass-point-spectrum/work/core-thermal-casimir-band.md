# Thermal Casimir concentration in an actual band

The full Pauli Yukawa Gibbs state has normalized fermion Casimir mean $4d/N^2-\tanh^2(2ux\sqrt d/N)$, and the moment-compatible outlier has the same limit $4-\tanh^2(2ux)\in[3,4]$. Every full quasifree state satisfies $\operatorname{Var}(C_F)\le4128N^2d$. Thus the actual high-Casimir projection, whose normalized threshold tends to zero, retains almost all of the Gibbs trace on a fixed-thickness phase tube.

Writing $d=N^2-1$ and $A_N=N^{-3}C_F$, the exact Pauli mean and the uniform variance bound are

$$
\operatorname{Tr}(\rho_{u,y^0}A_N)
=4\frac d{N^2}-\tanh^2\!\left(2ux\frac{\sqrt d}N\right),
\tag{1}
$$

$$
\operatorname{Var}_{\rho}(C_F)\le4128N^2d
\quad\text{for every full even quasifree state }\rho.
\tag{2}
$$

At the actual frame width $w=N^{-\alpha}$, $0<\alpha<1/3$, spatial concentration selects one configuration-independent band on a subset with a fixed fraction of the tube volume. This band retains the leading full fermion pressure. The exponential of the compressed Yukawa matrix also has the same leading pressure there. The positive-potential and moment-compatible phase lower bound therefore survives an actual sharp high-Casimir projection and an actual band restriction, for every common fixed thermal parameter, on any domain containing the constructed tube.

The surviving band may move with the thermal parameter. These results do not rule out a choice of different thermal parameters for different bands, do not control the actual band free kinetic trace, and do not give a lower bound for the physical interacting heat trace. An additional actual spatial mask can remove the constructed tube. The original exact-point question remains unresolved.

This is a sixty-eighth-batch derivation, pending independent review. The accepted full-Clifford normalization, Pauli/outlier seed, fixed-volume tube and all-parameter phase construction are from [the interacting phase calculation](core-interacting-phase-coercivity.md). The actual band and native heat interface are from [the Casimir frame calculation](core-casimir-band-heat.md), and the actual high-Casimir cutoff is from [native low-capacity localization](core-low-capacity-localization.md). Their unchanged proofs are not re-audited. The mean, variance, spatial concentration, compressed-fiber lower bound and projected phase statements below are proved here. No external source or numerical input is used.

## Full Clifford normalization

Put $d=N^2-1$. Let $V=\mathbb R^{16}\otimes\mathfrak{su}(N)$ be the real one-particle space of dimension $16d$, with Majoranas

$$
\{c_I,c_J\}=2\delta_{IJ}I.
$$

Choose color generators orthonormal for the fundamental Hilbert–Schmidt metric, so the adjoint Casimir is $2N$. Write $T_a$, $a=1,\ldots,d$, for their real skew actions on $V$. Thus

$$
-\operatorname{Tr}(T_aT_b)=32N\delta_{ab},\qquad
\sum_aT_a^2=-2NI_V.
\tag{3}
$$

The full spin lift and its Casimir are

$$
L_a=\frac i4\sum_{I,J}(T_a)_{IJ}c_Ic_J,
\qquad C_F=\sum_aL_a^2,\qquad A_N=N^{-3}C_F.
\tag{4}
$$

This is the complete Clifford module, equivalently the exterior Fock module of eight complex adjoint copies. Both parities and every Spin(9) type are retained. The accepted operator bound is $0\le A_N<24$.

For an even quasifree state $\rho$, define

$$
\Gamma_{IJ}=\frac i2\operatorname{Tr}\rho[c_I,c_J],
\qquad S=I-i\Gamma.
\tag{5}
$$

Then $\Gamma$ is real skew, $\|\Gamma\|\le1$, $0\le S\le2I$, and $\|\Gamma\|_{\mathrm{HS}}\le4\sqrt d$. The Gibbs state of interest is

$$
\rho_{u,y}=\frac{e^{-2ud\Phi(y)}}{
\operatorname{Tr}_{\mathcal F}e^{-2ud\Phi(y)}}.
\tag{6}
$$

Evenness here means vanishing odd Majorana moments; it does not restrict the trace to a parity sector.

Let $S_y$ be the real skew one-body Yukawa matrix, with Hermitian version $B_y=iS_y$. A harmless simultaneous choice of sign fixes

$$
\Gamma_{u,y}=i\tanh\left(u\sqrt{\frac dN}\,B_y\right),
\qquad
\operatorname{Tr}B_z^2=32N|z|^2.
\tag{7}
$$

In this convention $S_y$ is a sum of the color skew adjoint matrices tensored with the nine real symmetric gamma matrices. A change of the common sign of $S_y$ changes $\Gamma$ by a sign and leaves every Casimir formula below unchanged.

## Wick mean and the adjoint channel

The elementary four-point Wick identity gives

$$
m_a:=\langle L_a\rangle=-\frac14\operatorname{Tr}(T_a\Gamma),
\qquad
\operatorname{Var}(L_a)
=\frac18\left(\|T_a\|_{\mathrm{HS}}^2
-\operatorname{Tr}(T_a\Gamma T_a\Gamma)\right).
\tag{8}
$$

Summing gives the exact formula, valid without setting any charge mean to zero,

$$
\boxed{\quad
\langle C_F\rangle
=4Nd+\sum_am_a^2
-\frac18\operatorname{Tr}\bigl(\mathcal L(\Gamma)\Gamma\bigr),
\qquad \mathcal L(X):=\sum_aT_aXT_a.
\quad}
\tag{9}
$$

The channel satisfies

$$
\|\mathcal L(X)\|_{\mathrm{HS}}\le2N\|X\|_{\mathrm{HS}},
\qquad \|\mathcal L(X)\|\le2N\|X\|.
\tag{10}
$$

For example, replace the last $T_a$ by $-T_a^*$ and apply the matrix row-column inequality with both squared sums equal to $2NI$. If $X$ is any color adjoint matrix tensored with a fixed spin matrix, the adjoint Casimir identity yields the sharper equality

$$
\boxed{\qquad \mathcal L(X)=-NX.\qquad}
\tag{11}
$$

Indeed $\sum_a[T_a,[T_a,X]]=-2NX$, while expanding the same double commutator using (3) gives $-4NX-2\mathcal L(X)$.

## Exact Pauli mean

For even $N=2k$, use the accepted seed

$$
y_1=\frac a{\sqrt N}\sigma_3\otimes I_k,
\qquad y_2=\frac b{\sqrt N}\sigma_1\otimes I_k,
\qquad a^2+b^2=x^2.
\tag{12}
$$

Its quartic potential is $U=2da^2b^2/N^2$. The nonzero one-body frequencies are $\nu_0=2x/\sqrt N$, each sign with multiplicity $4N^2$; the remaining modes are zero. Put

$$
r=\tanh\left(u\sqrt{\frac dN}\nu_0\right)
=\tanh\left(2ux\frac{\sqrt d}N\right).
\tag{13}
$$

Functional calculus on the three-point spectrum gives exactly

$$
\Gamma=-\frac r{\nu_0}S_y,\qquad
\|\Gamma\|_{\mathrm{HS}}^2=8N^2r^2.
\tag{14}
$$

All $m_a$ vanish: each term in $S_y$ has one gamma matrix with zero spin trace. By (11), $\mathcal L(\Gamma)=-N\Gamma$. Since $\operatorname{Tr}\Gamma^2=-\|\Gamma\|_{\mathrm{HS}}^2$, (9) gives

$$
\boxed{\quad
\langle C_F\rangle=4Nd-N^3r^2.
\quad}
\tag{15}
$$

This proves (1). The Casimir mean and full Gibbs pressure are both independent of $a/b$, although $U$ varies over $[0,dx^4/(2N^2)]$. In particular, this high-Casimir mean is not an artifact of setting the actual positive potential floor to zero.

## Outlier mean and its exact expression

For odd $N$, let $M=N-1$, $\alpha=cN^{-2/3}$, and use

$$
\begin{aligned}
y_1^0&=0\oplus\frac a{\sqrt M}\sigma_3\otimes I_{M/2},\\
y_2^0&=0\oplus\frac b{\sqrt M}\sigma_1\otimes I_{M/2},\\
y_9^0&=v\operatorname{diag}(1,-I_M/M),
\end{aligned}
\quad
v^2=\alpha x^2M/N,
\tag{16}
$$

$$
x_b^2=a^2+b^2=x^2(1-\alpha),\qquad
a^2b^2=\frac{U_*N}{2(N+1)}.
\tag{17}
$$

Then $|y^0|=x$, $U(y^0)=U_*$ exactly. The accepted moment calculation gives $Z\sim c^2N^{-1/3}$, $W\to c^3$, and $\rho\sim\sqrt cN^{-1/3}$, with strict margins chosen for the actual moment gate and any compatible critical cap.

The bulk frequency and its occupation are

$$
\nu_0=\frac{2x_b}{\sqrt M},\qquad
r_B=\tanh\left(2ux_b\sqrt{\frac{N+1}{N}}\right),\qquad
\ell=\frac{r_B}{\nu_0}.
\tag{18}
$$

Let $y^{\mathrm{bulk}}$ mean (16) with the ninth matrix removed, still regarded as an $N$-color tuple. Define the comparison covariance

$$
\widetilde\Gamma=-\ell S_{y^{\mathrm{bulk}}}.
\tag{19}
$$

It agrees with the actual covariance on bulk endomorphisms and on the remaining scalar color direction. Its operator norm is at most one: the bulk eigenvalues of $B_{y^{\mathrm{bulk}}}$ have magnitude $\nu_0$, and its cross eigenvalues have magnitude at most $(a+b)/\sqrt M\le\nu_0$. Hence

$$
\Delta:=\Gamma-\widetilde\Gamma
\quad\text{is supported on the two cross blocks},\qquad
\operatorname{rank}\Delta\le32M,\qquad \|\Delta\|\le2.
\tag{20}
$$

Both the actual state and (19) have zero charge means. For the actual state the odd functional calculus of its three active gamma directions has only Clifford grades one and three, both with zero spin trace. For the comparison this follows directly as in (14).

Equations (7), (11), and (19) give

$$
\|\widetilde\Gamma\|_{\mathrm{HS}}^2=8NM r_B^2,
\qquad \mathcal L(\widetilde\Gamma)=-N\widetilde\Gamma.
\tag{21}
$$

Expanding (9) therefore gives the exact useful formula

$$
\langle C_F\rangle
=4Nd-N^2M r_B^2
-\frac18\left[-2N\operatorname{Tr}(\widetilde\Gamma\Delta)
+\operatorname{Tr}(\mathcal L(\Delta)\Delta)\right].
\tag{22}
$$

The bracket has absolute value at most $12N\operatorname{rank}\Delta$, by (10), (20), and $\|\widetilde\Gamma\|\le1$. Thus

$$
\boxed{\quad
N^{-3}\langle C_F\rangle
=4\frac d{N^2}-\frac MN r_B^2+E_N,
\qquad |E_N|\le\frac{48M}{N^2}\le\frac{48}N.
\quad}
\tag{23}
$$

The complete scalar form of the remainder can also be given. Set

$$
g=vN/M,\quad \kappa_u=u\sqrt{d/N},\quad
\nu_\pm=\sqrt{g^2+(a\pm b)^2/M},
$$

$$
f_\pm=\frac{\tanh(\kappa_u\nu_\pm)}{\nu_\pm},
\quad f_0=\frac{f_++f_-}{2},\quad f_1=\frac{f_+-f_-}{2},
\tag{24}
$$

using the continuous value $f_\pm=\kappa_u$ at a zero frequency. Define

$$
D_1=\frac{a(f_0-\ell)+bf_1}{\sqrt M},\qquad
D_2=\frac{b(f_0-\ell)+af_1}{\sqrt M},\qquad
D_9=gf_0,\qquad D_3=gf_1,
$$

$$
\mathcal R=x_b^2(f_0-\ell)+2abf_1.
\tag{25}
$$

Then the exact mean is

$$
\boxed{\begin{aligned}
\langle C_F\rangle={}&4Nd-N^2M r_B^2-8N\ell\mathcal R\\
&-4M\left(D_1^2+D_2^2+D_3^2+ND_9^2\right).
\end{aligned}}
\tag{26}
$$

Here is the reduction of (22) to (26). On one cross block set
$B=\sigma_3\gamma^1$, $C=\sigma_1\gamma^2$, $E=BC$.
The Hermitian one-body matrix is, up to common sign or a spin conjugation,
$h=g\gamma^9+(aB+bC)/\sqrt M$.
Since $B,C$ commute and $\gamma^9$ anticommutes with both,

$$
\tanh(\kappa_u h)=h(f_0+f_1E).
$$

Consequently the Hermitian version of $\Delta$ on that block is
$D_1B+D_2C+D_9\gamma^9+D_3\gamma^9E$.
These four matrices are trace orthogonal, each with squared Hilbert–Schmidt norm $16M$. Only the $D_9$ term has a nonzero color partial trace.

Only the block-diagonal color generators contribute to
$\operatorname{Tr}(\mathcal L(\Delta)\Delta)$.
On one cross block their channel is

$$
X\longmapsto-I_M\otimes\operatorname{Tr}_{\mathrm{color}}X-X.
\tag{27}
$$

To see this, use the fundamental completeness identity
$\sum_{a\in\mathfrak{su}(M)}t_aXt_a
=I_M\otimes\operatorname{Tr}_{\mathrm{color}}X-X/M$.
The remaining normalized diagonal generator has cross eigenvalue gap
$\sqrt{N/M}$, so its skew action contributes $-(N/M)X$.
Off-diagonal generators take a cross block to the diagonal blocks and hence give zero after both compressions by $\Delta$.
Taking both cross orientations gives

$$
\operatorname{Tr}(\widetilde\Gamma\Delta)=-32\ell\mathcal R,
\qquad
\operatorname{Tr}(\mathcal L(\Delta)\Delta)
=32M(D_1^2+D_2^2+D_3^2+ND_9^2),
$$

which proves (26). The estimate (23) is usually more convenient than this exact expression.

Since $x_b=x\sqrt{1-cN^{-2/3}}$, (23) yields, for every fixed $u,x,c$,

$$
\boxed{\quad
\mu_N(u,y^0):=N^{-3}\langle C_F\rangle
=s(u,x)+O_{u,x,c}(N^{-2/3}),
\qquad s(u,x)=4-\tanh^2(2ux)\in[3,4].
\quad}
\tag{28}
$$

## Uniform full-quasifree variance

The following finite-dimensional proof requires no assumption about the charge means in (8).

Associate to $T_a$ its real two-form $t_a$. With the usual orthonormal increasing exterior basis,

$$
\langle t_a,t_b\rangle=16N\delta_{ab},\qquad
\Omega=\sum_at_a\wedge t_a.
\tag{29}
$$

If $\operatorname{Cl}$ sends an increasing exterior monomial to its Majorana product, the exact Clifford identity is

$$
C_F=4Nd\,I-\frac14\operatorname{Cl}(\Omega).
\tag{30}
$$

Exterior multiplication $\Lambda^2V\otimes\Lambda^2V\to\Lambda^4V$ has norm $\sqrt6$, so

$$
\|\Omega\|^2\le6\sum_{a,b}\langle t_a,t_b\rangle^2
=1536N^2d.
\tag{31}
$$

Let $\gamma$ be the two-form of $\Gamma$, with $\|\gamma\|^2\le8d$, and put $C=\iota_\gamma\Omega$. In state-Wick notation, subtracting the mean in (30) gives

$$
C_F-\langle C_F\rangle
=-\frac14W_4(\Omega)+\frac i4W_2(C).
\tag{32}
$$

The state-Wick inner product of different degrees vanishes; in degree $p$ its Gram matrix is $\Lambda^p S$. This follows directly from Wick pairing: subtraction cancels internal pairings, leaving only cross pairings, whose signed sum is the determinant of the corresponding $S$ minor. Since $0\le S\le2I$,

$$
\operatorname{Var}(C_F)
=\frac1{16}\left[
\langle\Omega,(\Lambda^4S)\Omega\rangle
+\langle C,(\Lambda^2S)C\rangle\right]
\le\|\Omega\|^2+\frac14\|C\|^2.
\tag{33}
$$

The needed structured contraction identity is

$$
C=2\sum_a\langle\gamma,t_a\rangle t_a
+2\operatorname{form}(\mathcal L(\Gamma)).
\tag{34}
$$

It follows by contracting the four indices of $t_a\wedge t_a$. The first term is $32N$ times an orthogonal projection of $\gamma$; by (10), the second has norm at most $4N\|\gamma\|$. Hence

$$
\|C\|\le36N\|\gamma\|,
\qquad \|C\|^2\le10368N^2d.
\tag{35}
$$

Equations (31), (33), and (35) prove

$$
\operatorname{Var}(C_F)\le(1536+2592)N^2d=4128N^2d.
\tag{36}
$$

When every $m_a=0$, the first term in (34) vanishes and the constant improves to $1568$. The uniform result (36) applies at arbitrary configurations, including the full perturbation tube with all nine gamma directions active.

## Actual band probability

For the true mean $\mu_N=N^{-3}\langle C_F\rangle$, let

$$
P_{\mu_N,w}=\mathbf1_{[\mu_N-w,\mu_N+w]}(A_N).
$$

The spectral inequality

$$
I-P_{\mu_N,w}\le
\frac{(C_F-N^3\mu_N)^2}{N^6w^2}
$$

and (36) give the actual joint-trace estimate

$$
\boxed{\quad
\operatorname{Tr}_{\mathcal F}
\bigl(P_{\mu_N,w}e^{-2ud\Phi(y)}\bigr)
\ge\left(1-\frac{4128}{N^2w^2}\right)
\operatorname{Tr}_{\mathcal F}e^{-2ud\Phi(y)}.
\quad}
\tag{37}
$$

Its right prefactor may be replaced by zero if negative. The estimate follows by taking the state expectation of a positive spectral inequality. It is valid even when the state and the spectral projection do not commute.

For the Pauli seed, $\mu_N-s(u,x)=O(N^{-2})$; for the outlier, (28) gives $O(N^{-2/3})$. Therefore the actual fixed-center band

$$
P_{s,w}=\mathbf1_{[s(u,x)-w,s(u,x)+w]}(A_N),
\qquad w=N^{-\alpha},\quad0<\alpha<1/3,
$$

contains the true-mean band of half-width $w/2$ for all sufficiently large $N$. At either seed,

$$
\boxed{\quad
\operatorname{Tr}_{\mathcal F}\bigl(P_{s,w}e^{-2ud\Phi}\bigr)
\ge\left(1-16512N^{-2+2\alpha}\right)
\operatorname{Tr}_{\mathcal F}e^{-2ud\Phi}.
\quad}
\tag{38}
$$

The variance result itself permits $\alpha<1$; the stated range is the actual mass-compatible frame range, and also safely dominates the outlier mean error. Equations (37)–(38) concern precisely the joint projection–Gibbs trace retained in the accepted band heat interface. They do not replace it with the exponential of a compressed Yukawa matrix.

## Mean stability for the actual tube

For two covariances $\Gamma,\Gamma'$, Bessel's inequality from (3) gives

$$
\|m(\Gamma)-m(\Gamma')\|_{\ell^2}
\le\sqrt{2N}\,\|\Gamma-\Gamma'\|_{\mathrm{HS}},
\qquad \|m(\Gamma)\|\le\sqrt{2N}\|\Gamma\|_{\mathrm{HS}}.
\tag{39}
$$

The charge-square contribution to the difference of (9) is at most
$16N\sqrt d\|\Gamma-\Gamma'\|_{\mathrm{HS}}$.
The channel contribution is at most
$2N\sqrt d\|\Gamma-\Gamma'\|_{\mathrm{HS}}$.
Thus

$$
|\mu_N(\Gamma)-\mu_N(\Gamma')|
\le\frac{18\sqrt d}{N^2}\|\Gamma-\Gamma'\|_{\mathrm{HS}}.
\tag{40}
$$

No operator-Lipschitz theorem is needed to apply this to the Gibbs covariance. For Hermitian $B,B'$, resolve their two orthonormal eigenbases. The identity

$$
\|f(B)-f(B')\|_{\mathrm{HS}}^2
=\sum_{j,k}|f(\lambda_j)-f(\lambda_k')|^2
|\langle v_j,v_k'\rangle|^2
$$

shows that any scalar Lipschitz constant of $f$ is also a Hilbert–Schmidt Lipschitz constant. Applying this to $\tanh$, and then using (7), gives

$$
\|\Gamma_{u,y+z}-\Gamma_{u,y}\|_{\mathrm{HS}}
\le\sqrt{32}\,u\sqrt d\,|z|.
\tag{41}
$$

Consequently the true normalized mean is globally Lipschitz in the complete configuration space:

$$
\boxed{\qquad
|\mu_N(u,y+z)-\mu_N(u,y)|
\le72\sqrt2\,\frac d{N^2}u|z|
\le72\sqrt2\,u|z|.
\qquad}
\tag{42}
$$

There is a sharper one-sided estimate around either seed because its charge means vanish. The new charge-square term is nonnegative, so (9)–(10) and (41) give

$$
\boxed{\quad
\mu_N(u,y^0+z)\ge\mu_N(u,y^0)-8\sqrt2\,u|z|.
\quad}
\tag{43}
$$

A corresponding two-sided estimate is

$$
|\mu_N(u,y^0+z)-\mu_N(u,y^0)|
\le8\sqrt2\,u|z|+64u^2|z|^2.
\tag{44}
$$

Thus for each fixed $u>0$, a radius $\eta\le1/(16\sqrt2u)$ keeps the mean at least $5/2-o(1)$ on the entire Hilbert–Schmidt ball around the seed. It may be decreased further to meet the already established strict potential-floor, annular, moment, and optional cap margins. The radius is fixed before the limit in $N$; no $N$-dependent shrinkage is necessary for this high-Casimir conclusion.

For any normalized high-Casimir cutoff level $\theta_N\to0$, (36) and (43) then imply, uniformly on that tube,

$$
\operatorname{Tr}\rho_{u,y}\mathbf1_{[\theta_N,24]}(A_N)
\ge1-O(N^{-2}).
\tag{45}
$$

For instance, once every mean is at least two and $\theta_N\le1$, the missed mass is at most $4128/N^2$. This applies to the vanishing normalized thresholds associated with $N^2/r^2$ on the outlier scale $r^2\asymp N^{-2/3}$. A scalar profile that equals one above such a threshold has the same conclusion.

The native high-Casimir projection has the form $R_N=\mathbf1_{(\theta_N,\infty)}(A_N)$, with $\theta_N=O((Na_N^2)^{-1})$ for the real cap parameter $a_N$. Hence $\theta_N\to0$ whenever $a_N\sqrt N\to\infty$, including the compatible critical scale $a_N\asymp N^{-1/3}$ and the accepted slower cap. Its sharp spectral boundary causes no difficulty in (45).

## One fixed band on a spatial tube

Pointwise Lipschitz control alone would only locate the thermal mean in an interval of fixed width $O(u\eta)$. Shrinking the spatial tube to radius $O(w/u)$ would pay a leading $d\log N$ volume cost. Spatial concentration on the original high-dimensional ball avoids that loss.

Let $B_{n,\eta}$ be the Euclidean ball of perturbations $z$ in the complete $n=9d$ dimensional configuration space. The accepted tube is

$$
\mathcal B_{N,\eta}
=\left\{z:\ |z|\le\eta,\quad
\left(\sum_{i=1}^9\|z_i\|_{\rm op}^2\right)^{1/2}
\le\frac{20\eta}{\sqrt N}\right\},
\qquad
|\mathcal B_{N,\eta}|\ge\frac12|B_{n,\eta}|.
\tag{S1}
$$

The constant $20$ and the volume estimate are precisely the accepted tube construction; their proof is not repeated. Choose $\eta$ with all its strict potential, annular, moment and optional cap margins, and impose in addition

$$
\eta\le\frac{c_*}{u},\qquad c_*:=\frac1{32\sqrt2}.
\tag{S2}
$$

The Pauli or outlier seed mean is at least $3-o(1)$ uniformly in $u$, by (15) or (23). Equations (43) and (S2) therefore put every mean on $y^0+B_{n,\eta}$ above $5/2$ for all sufficiently large $N$. The geometric tube conditions are only needed on $\mathcal B_{N,\eta}$; this mean assertion holds on the entire Euclidean ball.

Define the scalar average

$$
\overline\mu_N(u,\eta)
=\frac1{|B_{n,\eta}|}\int_{B_{n,\eta}}
\mu_N(u,y^0+z)\,dz.
\tag{S3}
$$

The center in (S3) may depend on the rank and thermal parameter but is independent of the configuration being integrated. For a uniformly distributed $z$ in the ball, (42) implies

$$
\boxed{\qquad
\operatorname{Var}_{z\in B_{n,\eta}}
\bigl(\mu_N(u,y^0+z)\bigr)
\le\frac{3456u^2\eta^2}{N^2}.
\qquad}
\tag{S4}
$$

Here is a direct proof of the spatial estimate. A scalar $L$-Lipschitz function on the ball has conditional angular variance at radius $r$ at most $L^2r^2/(n-1)$. This is the sphere Poincaré inequality: in the spherical harmonic expansion the first nonconstant eigenvalue is $n-1$, and the tangential gradient is bounded by $Lr$ on the unit sphere. Approximation extends it to Lipschitz functions. The angular average is $L$-Lipschitz as a function of $r$. The radial density is $nr^{n-1}/\eta^n$, with

$$
\operatorname{Var}(r)
=\frac{n\eta^2}{(n+2)(n+1)^2}\le\frac{\eta^2}{n^2}.
$$

For two independent radii, the difference formula for variance bounds the variance of that angular average by $L^2\operatorname{Var}(r)$. Conditional variance therefore gives

$$
\operatorname{Var}(f(z))
\le\frac{2L^2\eta^2}{n-1}.
$$

Use $L=72\sqrt2u$ from (42) and $n-1=9N^2-10\ge6N^2$ for $N\ge2$ to obtain (S4).

For $w=N^{-\alpha}$, $0<\alpha<1/3$, set

$$
E_{N,u,\eta,w}
=\left\{z\in\mathcal B_{N,\eta}:\quad
|\mu_N(u,y^0+z)-\overline\mu_N(u,\eta)|\le w/2\right\}.
$$

Chebyshev's inequality and (S1), (S4) give

$$
|E_{N,u,\eta,w}|
\ge\left(\frac12-
\frac{13824u^2\eta^2}{N^2w^2}\right)|B_{n,\eta}|
\ge\frac13|B_{n,\eta}|
\tag{S5}
$$

for all sufficiently large $N$. Every configuration in this set satisfies the already established strict geometric conditions. Its radius $\eta$ is independent of $N$.

For the single actual band $P_{\overline\mu_N,w}$, (36) now gives uniformly on $E_{N,u,\eta,w}$

$$
\boxed{\quad
\operatorname{Tr}\bigl(P_{\overline\mu_N,w}e^{-2ud\Phi(y^0+z)}\bigr)
\ge(1-\delta_{N,w})
\operatorname{Tr}e^{-2ud\Phi(y^0+z)},
\qquad \delta_{N,w}:=\frac{16512}{N^2w^2}.
\quad}
\tag{S6}
$$

Indeed a spectral value outside that band is at least $w/2$ from the true mean. This is a single band throughout the selected spatial set, not a different band at each point. Since $\overline\mu_N\ge5/2$, $w\to0$ and $\theta_N\to0$, it is entirely within the actual high-Casimir sector for large $N$:

$$
P_{\overline\mu_N,w}R_N=P_{\overline\mu_N,w}.
\tag{S7}
$$

A positive interval of centers is available as well. If

$$
|s-\overline\mu_N|\le w/4,
\tag{S8}
$$

the distance from the true mean to the complement of $[s-w,s+w]$ is at least $w/4$. Thus (S6) holds for all these centers with

$$
\widehat\delta_{N,w}:=\frac{66048}{N^2w^2}
\tag{S9}
$$

in place of $\delta_{N,w}$. All those bands satisfy $P_{s,w}R_N=P_{s,w}$. The center interval has length $w/2$, whose logarithm is only $O(\log N)$. This supplies a genuine interval for the continuous band interface, rather than a lower bound at a single measure-zero center.

## The exponential of the compressed fiber

The projected trace and the exponential on the compressed fiber are different quantities. They nevertheless have the same leading pressure on the set just constructed. The following finite-dimensional estimate makes that statement quantitative without assuming commutation.

Let $\rho=e^{-2ud\Phi}/Z$, where $Z=\operatorname{Tr}e^{-2ud\Phi}$, on the complete Clifford module of dimension $D=2^{8d}$. For any orthogonal projection $P$, put

$$
p=\operatorname{Tr}(P\rho)=1-\delta>0,\qquad
\sigma=P\rho P/p,\qquad Q=I-P.
$$

When $0<\delta<1$, also put $\tau=Q\rho Q/\delta$ and $h_2(\delta)=-\delta\log\delta-(1-\delta)\log(1-\delta)$. The pinched state $\rho'=P\rho P+Q\rho Q$ has

$$
S(\rho')=h_2(\delta)+pS(\sigma)+\delta S(\tau)
\ge S(\rho).
$$

The inequality follows from the nonnegativity of relative entropy, because $D(\rho\Vert\rho')=S(\rho')-S(\rho)$; the logarithm of $\rho'$ is block diagonal. Using $S(\tau)\le\log D$ and $S(\rho)\ge0$ gives

$$
S(\sigma)\ge S(\rho)
-\frac{h_2(\delta)+\delta\log D}{p}.
\tag{C1}
$$

Schatten Cauchy--Schwarz applied to $P\rho^{1/2}\rho^{1/2}Q$ gives $\|P\rho Q\|_1\le\sqrt{p\delta}$. Consequently

$$
\left|\operatorname{Tr}(\sigma\Phi)-\operatorname{Tr}(\rho\Phi)\right|
\le2\|\Phi\|(\delta+\sqrt{p\delta})
\le4\|\Phi\|\sqrt\delta.
\tag{C2}
$$

The Gibbs variational identity on $\operatorname{ran}P$, which is another immediate consequence of relative entropy nonnegativity, gives

$$
\begin{aligned}
\log\operatorname{Tr}_{\operatorname{ran}P}
e^{-2ud(P\Phi P)|_{\operatorname{ran}P}}
&\ge S(\sigma)-2ud\operatorname{Tr}(\sigma\Phi)\\
&\ge\log Z-8ud\|\Phi\|\sqrt\delta
-\frac{h_2(\delta)+\delta\log D}{1-\delta}.
\end{aligned}
\tag{C3}
$$

The case $\delta=0$ follows by continuity, or directly by using $\sigma=\rho$. On the actual bounded configuration domain, $\|\Phi(y)\|\le4\sqrt2R$. For $0\le\delta\le1/2$, define

$$
\mathcal L_N(\delta;u,R)
=32\sqrt2uR\,d\sqrt\delta
+16d\delta\log2+2h_2(\delta).
\tag{C4}
$$

Scalar Jensen in an eigenbasis of the compressed Hermitian matrix gives the upper bound below; (C3) gives its lower bound:

$$
\boxed{\quad
e^{-\mathcal L_N(\delta;u,R)}\operatorname{Tr}e^{-2ud\Phi}
\le\operatorname{Tr}_{\operatorname{ran}P}e^{-2ud(P\Phi P)|_{\operatorname{ran}P}}
\le\operatorname{Tr}(Pe^{-2ud\Phi})
\le\operatorname{Tr}e^{-2ud\Phi}.
\quad}
\tag{C5}
$$

If only $1-\operatorname{Tr}(P\rho)\le\delta_0\le1/2$ is known, (C5) holds with $\delta_0$ because each term in (C4) is increasing on that interval. Applying (C5) with (S6) or (S9), for fixed $u,R$, gives

$$
\frac{\mathcal L_N(\widehat\delta_{N,w};u,R)}d
=O_{u,R}\!\left(N^{-1+\alpha}+N^{-2+2\alpha}\right)
+o(1)\longrightarrow0.
\tag{C6}
$$

Thus even the actual compressed fiber exponential keeps the leading Gibbs pressure. This is stronger than the projected-trace assertion alone. It still concerns a finite Clifford matrix at each configuration; it contains no bosonic kinetic operator.

## Actual projected phase lower bound

For a fixed band projection $P_{s,w}$, define the two complete classical phase integrals

$$
\begin{aligned}
\mathcal Z^{\rm pr}_{N,s,w}(t,u;D_N)
&=\left(\frac d{4\pi t}\right)^{n/2}
\int_{D_N}e^{-2udU(y)}
\operatorname{Tr}\bigl(P_{s,w}e^{-2ud\Phi(y)}\bigr)\,dy,\\
\mathcal Z^{\rm co}_{N,s,w}(t,u;D_N)
&=\left(\frac d{4\pi t}\right)^{n/2}
\int_{D_N}e^{-2udU(y)}
\operatorname{Tr}_{\operatorname{ran}P_{s,w}}
e^{-2ud(P_{s,w}\Phi(y)P_{s,w})|_{\operatorname{ran}P_{s,w}}}\,dy.
\end{aligned}
\tag{P1}
$$

Here $D_N\subset B_R$ must actually contain $y^0+\mathcal B_{N,\eta}$. A mere inclusion of $D_N$ in a larger annulus is insufficient. Define $\mathcal Z_N^{\rm high}$ by replacing $P_{s,w}$ in the first line with $R_N$.

The accepted geometric tube bounds are, uniformly for $z\in\mathcal B_{N,\eta}$,

$$
U(y^0+z)\le U_{+,N},\qquad
U_{+,N}\longrightarrow(\sqrt{U_*}+q_\eta)^2,
\qquad q_\eta=2x\eta+20\eta^2,
\tag{P2}
$$

and the full trace comparison is

$$
\operatorname{Tr}e^{-2ud\Phi(y^0+z)}
\ge e^{-8\sqrt2ud\eta}\operatorname{Tr}e^{-2ud\Phi(y^0)}.
\tag{P3}
$$

The lower potential floor, annular support, real cap when imposed, and moment gate all hold throughout this same geometric tube by the accepted strict margins. The selected spatial set in (S5) preserves them.

For every center in (S8), integrate only over that selected set. Equations (S5), (S9), (C5), (P2) and (P3) give

$$
\boxed{\quad
\mathcal Z^\#_{N,s,w}(t,u;D_N)
\ge\frac{c^\#_{N,w}}{3\Gamma(n/2+1)}
\left(\frac{d\eta^2}{4t}\right)^{n/2}
e^{-2ud(U_{+,N}+4\sqrt2\eta)}
\operatorname{Tr}e^{-2ud\Phi(y^0)},
\quad \#\in\{{\rm pr},{\rm co}\},
\quad}
\tag{P4}
$$

where

$$
c^{\rm pr}_{N,w}=1-\widehat\delta_{N,w},\qquad
c^{\rm co}_{N,w}
=\exp[-\mathcal L_N(\widehat\delta_{N,w};u,R)].
\tag{P5}
$$

These constants are positive for all sufficiently large ranks and have $d^{-1}\log c^\#_{N,w}\to0$. The factor $1/3$ comes from a volume fraction, not from a change to the dimension of the original configuration space. The full $d\log d$ volume cost still cancels against the kinetic scalar prefactor.

For the actual outlier seed along odd $N$, the accepted exact trace gives

$$
\lim_{N\to\infty,\ N\ {\rm odd}}
\frac1d\log\operatorname{Tr}e^{-2ud\Phi(y^0)}
=8\log2+4\log\cosh(2ux).
$$

Stirling's formula in (P4) therefore proves

$$
\boxed{\begin{aligned}
\liminf_{N\to\infty,\ N\ {\rm odd}}
\inf_{|s-\overline\mu_N|\le w/4}
\frac1d\log\mathcal Z^\#_{N,s,w}(t,u;D_N)
\ge F(t,u;x,U_*,\eta):={}&
\frac92\log\frac{e\eta^2}{18t}
+8\log2+4\log\cosh(2ux)\\
&-2u\left[(\sqrt{U_*}+q_\eta)^2+4\sqrt2\eta\right].
\end{aligned}}
\tag{P6}
$$

The same bound holds for $\mathcal Z_N^{\rm high}$, directly from (45), or by the inclusion (S7). Since the interval (S8) has length $w/2$, it also holds for the integral of either phase in (P1) over all high-Casimir band centers: multiplying by $w/2$ changes the logarithm by $o(d)$.

The collective projection identity gives a separate useful exact statement. For every positive Gibbs operator, commutation between $R_N$ and $P_{s,w}$ suffices to give

$$
\int_{\mathbb R}\operatorname{Tr}
\bigl(R_NP_{s,w}e^{-2ud\Phi(y)}\bigr)\,ds
=2w\operatorname{Tr}\bigl(R_Ne^{-2ud\Phi(y)}\bigr).
\tag{P7}
$$

For the actual smooth frame $F_{s,w}$, the analogous integral with $P_{s,w}$ replaced by $F_{s,w}^2$ equals $\operatorname{Tr}(R_Ne^{-2ud\Phi(y)})$. Neither identity requires $\Phi$ to commute with either factor. The fixed-band result (P6) contains additional information: one actual band, and even an interval of its centers, retains the full leading phase lower bound on a spatial set of fixed volume fraction.

## The full thermal-parameter range

The extra mean constraint (S2) does not reopen the intermediate-temperature gap of the earlier two-tube obstruction. The proof below records the required radius choice instead of assuming that the original fixed radii work at arbitrarily large $u$.

Use the earlier large-annulus assumptions: the inner radius is bounded above by a fixed $\overline x_0$; the positive potential floor obeys $0<u_0(R)\le A_0/R^2$; and the moment thresholds are bounded above independently of $R$. Choose a fixed inner seed radius $x_A>\max(\overline x_0,1)$ and a fixed $U_*\in(0,x_A^4/2)$. Choose geometric radii $\eta_A^0>0$ and $2b/R$ with the strict margins of the accepted two-tube construction. The outer center is $x_B=R/2$.

The actual domain $D_{N,R}$ must contain these two geometric tubes. A critical real cap requires the same explicit compatibility condition as before; a cap with $a_NN^{1/3}\to\infty$ contains them automatically. For each fixed $u>0$, now use the smaller radii

$$
\eta_A(u)=\min\{\eta_A^0,c_*/u\},\qquad
\eta_B(u)=\min\{2b/R,c_*/u\}.
\tag{T1}
$$

Both are fixed before $N\to\infty$, and both reduced tubes are contained in the original geometric tubes. Their geometric and moment conditions persist, while (S2) holds. The potential-plus-perturbation budget of the outer tube obeys a uniform bound $K_*$ independent of $R,u$:

$$
(\sqrt{U_*}+2x_B\eta_B(u)+20\eta_B(u)^2)^2
+4\sqrt2\eta_B(u)\le K_*.
\tag{T2}
$$

For $u=qt$, $q\ge1$, denote by $\mathfrak Z_N(t,u;D_{N,R})$ any one of the following positive quantities:

* the actual high-Casimir projected phase $\mathcal Z_N^{\rm high}$;
* the supremum over the actual high-Casimir bands of either phase in (P1);
* the integral over those band centers of either phase in (P1).

For the latter two choices the centers can be restricted to $s-w>\theta_N$ and $s\le24+w$. The selected intervals (S8) lie within that range. Equation (P6) gives a lower bound from either reduced tube. In particular, for the outer tube,

$$
\liminf_{N\to\infty,\ N\ {\rm odd}}
\frac1d\log\mathfrak Z_N(u/q,u;D_{N,R})
\ge B_R(u,q),
\tag{T3}
$$

where

$$
B_R(u,q)
=\frac92\log\frac qu+C_0+9\log\eta_B(u)
+(4R-2K_*)u,
\qquad C_0=\frac92\log\frac e{18}+4\log2.
\tag{T4}
$$

This uses $\log\cosh(2ux_B)\ge2ux_B-\log2$. Let

$$
u_R=\frac{3\log R}{R},\qquad
u_*=\frac{c_*R}{2b}.
$$

For all sufficiently large $R$, one has $u_R<u_*$ and $\eta_A(u)=\eta_A^0$ throughout $0<u\le u_R$. On that interval the inner tube gives

$$
\liminf_{N\to\infty,\ N\ {\rm odd}}
\frac1d\log\mathfrak Z_N(u/q,u;D_{N,R})
\ge\frac92\log\frac qu+C_A-2K_Au,
\tag{T5}
$$

with fixed $C_A,K_A$ independent of $R,u,q$.

Fix any $L\ge0$. For large enough $R$, put $D_R=4R-2K_*-L/R^2\ge3R$. Subtracting $Lu/R^2$ from (T4) gives the continuous piecewise expression

$$
B_R(u,q)-\frac{Lu}{R^2}
=\begin{cases}
\displaystyle \frac92\log\frac qu+C_B-9\log R+D_Ru,
&u\le u_*,\\[1mm]
\displaystyle \frac92\log q-\frac{27}2\log u
+C_0+9\log c_*+D_Ru,
&u\ge u_*,
\end{cases}
\quad C_B=C_0+9\log(2b).
\tag{T6}
$$

The derivative of its first branch is $D_R-9/(2u)>0$ for $u\ge u_R$ and large $R$. The derivative of its second branch is $D_R-27/(2u)>0$ for $u\ge u_*$ and large $R$. Thus its minimum for $u\ge u_R$ is at $u_R$. There $D_Ru_R\ge9\log R$, canceling the explicit $-9\log R$ in the first branch. For $0<u\le u_R$, (T5), the monotonicity of $-\log u$ and the boundedness of $u_R$ give the same lower scale. Consequently there are constants $R_L,C_L$, independent of $u,q,R$, such that

$$
\boxed{\quad
\liminf_{N\to\infty,\ N\ {\rm odd}}
\frac1d\log\mathfrak Z_N(u/q,u;D_{N,R})
-\frac{Lu}{R^2}
\ge\frac92\log q+\frac92\log\frac R{\log R}-C_L
\quad}
\tag{T7}
$$

for every $R\ge R_L$ and every fixed $u>0$, $q\ge1$. The radius $R$ and thermal parameters are chosen before the rank limit. No uniform remainder for rank-dependent thermal parameters is claimed.

This proves that the previously established all-parameter classical obstruction survives the actual sharp high-Casimir projection. At each common fixed thermal parameter, at least one actual shrinking band preserves that obstruction. It also survives the compressed Clifford exponential rather than merely its Jensen upper bound. An additional scalar factor $e^{-Lud/R^2}$ is already included in (T7), as needed for the accepted bounded spherical and orbit Casimir floors.

## Consequence and remaining gap

The actual Casimir-frame heat interface retains

$$
\operatorname{Tr}\bigl(P_{s,w}e^{-2q\beta\Phi(y)}\bigr),
\qquad \beta=td,\quad u=qt.
\tag{H1}
$$

Equations (S6)--(P6) concern exactly that noncommuting joint trace on the genuine moment and positive-floor tube. They do not replace the full Clifford module by a selected spin or parity sector. The selected bands have centers at least $5/2$ for large rank, while the actual normalized high-Casimir threshold tends to zero. Thus that sharp threshold cannot remove these thermal contributions. The shrinking band restriction alone does not provide the missing exponential loss either: for each common thermal parameter there is a band retaining the phase lower bound, even after compression of the fiber exponential.

The center moves with the temperature. Already at the exact seed its limiting value is $4-\tanh^2(2ux)$. The conclusion therefore does not exchange the quantifiers between a band and its thermal parameter. It does not prove failure of an estimate that chooses a different thermal parameter independently for each fixed band. The actual band free kinetic factor $Z_{G,s,w}$ can also correlate with the fermion content; no lower bound on that physical factor is supplied here. Both qualifications remain material in the full band heat interface.

There is a further distinction from the new [quantum Casimir transport result](core-casimir-quantum-transport.md). That result controls the original quantum operator by the positive integral of genuine padded quantum restrictions,

$$
\mathcal A_{\beta,w}
=\int F_{s,w}e^{-\beta H_{J_s}}F_{s,w}\,ds,
\qquad J_s=[s-2w,s+2w],
\tag{H2}
$$

with an operator-norm error tending to zero at $\beta\asymp m_N^{-1}$ for the same range $0<\alpha<1/3$. The form restriction $H_{J_s}$ retains the bosonic kinetic and quartic terms, Gauss covariance and quantum Yukawa coupling. It is not the finite matrix $(P_{s,w}\Phi P_{s,w})|_{\operatorname{ran}P_{s,w}}$ in (C5). The thermal-fiber calculation here cannot evaluate or lower-bound the heat of that quantum restriction.

The resulting forward constraint is precise: Casimir localization is available at mass-compatible width and preserves the original quantum Gram, while the projected classical Clifford pressure can remain extensive in one of those bands. A useful negative physical exponent must obtain an additional estimate from actual band kinetic/covariance information or from interacting transverse quantum dynamics. None of the preceding inequalities implies positive-spectrum discreteness, balanced capture, or existence or nonexistence of the exact positive point-spectrum atoms asked for in the original problem.

## Forward interface

The sixty-ninth batch derives the sharp attained actual degree–Casimir curve, the full Clifford gradient transform, and an explicit physical band free-heat optimization. The resulting angular and entropy improvements still do not remove the thermal pressure by these comparisons. No tracial entropy deficit is silently treated as a Yukawa Gibbs deficit. See the [new derivation](core-band-kinetic-capacity.md).
