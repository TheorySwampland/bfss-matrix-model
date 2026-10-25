# A polynomial Pauli seed after actual color compression

Batch-96 update: [adaptive frequency alignment](core-compressed-anisotropic-seed.md) extends this actual proper-color floor to every spatial harmonic reference on the full rotated patch, with the same positive slope above $0.0885$. The [balanced pair family](core-balanced-pauli-polynomial.md) separately retains exact fiber balance and the original compressed balance-square cost. The [actual tube-source theorem](core-actual-heat-source-bridge.md) explains why these static fibers do not force physical occupation.

## Result and scope

A genuine Pauli ground vector can be represented by a gauge-equivariant polynomial of degree at most $2N^2$. Its weighted coefficient norm is only exponential in $N^2$ at fixed native parameters. Cauchy--Schwarz against the positive coherent gauge diagonal then gives a rank-one operator lower bound after an actual constant color compression. This pays the gauge weight directly; it does not transfer an exponentially small diagonal contribution from a small ordinary norm loss.

The same ground vector has a concentrated color Casimir near $(2-a^2b^2/x^4)Nd$. A fixed two-sided color window around that value retains its negative energy with an error of order the discarded norm squared. Combining the two facts with a full-volume polynomial transfer proves a positive large-time floor for the actual compressed Golden--Thompson comparison, uniformly over its isotropic oscillator parameter. An explicit patch lies inside the radius-two core and inside native matrix cap two.

The result does not cover arbitrary anisotropic harmonic references after color compression. It is not a lower bound on physical heat and does not establish source occupation, a balance constraint, or point-spectrum existence. These batch-95 derivations await independent review.

## The actual ground vector and color window

Take $N=2m$, $d=N^2-1$, $k=N^2$, $x^2=a^2+b^2$ and $a,b>0$. At the two-component Pauli tuple,

$$
y_1^0=\frac a{\sqrt N}\sigma_3\otimes I_m,
\qquad
y_2^0=\frac b{\sqrt N}\sigma_1\otimes I_m,
\qquad y_i^0=0\quad(i\ge3),
\tag{1}
$$

the [actual full ground calculation](core-gauge-diagonal-fiber.md) gives a normalized vector $\psi_N$ with

$$
\Phi(y^0)\psi_N=-G_N\psi_N,\qquad
G_N=\frac{4Nx}{\sqrt d},\qquad
\|\Phi(y^0)\|=G_N,\qquad
U(y^0)=\frac d{N^2}u,\qquad u=2a^2b^2.
\tag{2}
$$

This is the Slater vector with the complete negative one-particle band filled and all zero modes empty, in the complex polarization $J_{\rm spin}=\gamma_1\gamma_2\gamma_3$. That polarization and its Fock vacuum are gauge invariant. The same vector has the nonnegative full-group coefficient established in the cited calculation, although the polynomial argument below does not require positivity after projection.

Here is its color concentration in the actual normalization $A_N=C_G/(Nd)$. Put $r=a^2b^2/x^4\in(0,1/4]$. Then

$$
\boxed{
\langle C_G\rangle_{\psi_N}=N^3(2-r)-4Nr,\qquad
\mu_N:=\langle A_N\rangle_{\psi_N}
=2-r+\frac{2-5r}{d},\qquad
\operatorname{Var}_{\psi_N}(A_N)\le\frac{4128}{d}.
}
\tag{3}
$$

For the mean, use the normalized real skew Pauli matrix $T$ and the full covariance $K=\varepsilon T+\varepsilon_0(I+T^2)J_{\rm spin}$, where $\varepsilon,\varepsilon_0\in\{\pm1\}$ follow the chosen field and occupation conventions. All charge means vanish by the spin traces. In the charge-commutator norm, the active grades $\gamma_1,\gamma_2$ are orthogonal to $\gamma_{123}$ and $\gamma_3$ from $[A,T^2]J_{\rm spin}$. Multiplication by $J_{\rm spin}$ preserves the latter norm, so both signs drop out. Thus the finite traces in [the sea orbit calculation](core-yukawa-sea-orbit-cost.md), equations (12)--(16), give the three sector variances $N^3a^2/x^2$, $N^3b^2/x^2$, and $N^3-(N^3+4N)r$. Their sum proves the first two assertions in (3). The last assertion is the accepted full quasifree variance bound $\operatorname{Var}(C_G)\le4128N^2d$ from [thermal Casimir concentration](core-thermal-casimir-band.md), applied to this pure quasifree vector.

Let $P_N$ be a constant color spectral projection containing an interval $[\mu_N-w_N,\mu_N+w_N]$ of $A_N$. If $dw_N^2\to\infty$, then

$$
p_N:=\|P_N\psi_N\|^2=1-\delta_N,\qquad
0\le\delta_N\le\frac{4128}{dw_N^2}\longrightarrow0.
\tag{4}
$$

More generally replace $w_N$ by the distance from $\mu_N$ to the discarded spectrum. This applies to every fixed window whose interior contains $2-r$.

For all sufficiently large $N$, $p_N>0$. There is a sharper compression-energy estimate than a generic continuity bound. Set $B=\Phi(y^0)+G_NI\ge0$ and $Q_N=I-P_N$. Since $B\psi_N=0$ and $\|B\|=2G_N$,

$$
\begin{aligned}
v_N&=\frac{P_N\psi_N}{\sqrt{p_N}},\\
\langle v_N,P_N\Phi(y^0)P_Nv_N\rangle
&=-G_N+\frac{\langle Q_N\psi_N,BQ_N\psi_N\rangle}{p_N}
\le-G_N+\frac{2G_N\delta_N}{p_N}
=:-\widetilde G_N.
\end{aligned}
\tag{5}
$$

Thus $\widetilde G_N\to4x$. Equation (5) concerns the actual compressed matrix. It supplies no gauge-diagonal weight by itself.

## A gauge-equivariant polynomial ground section

The complex one-particle space has dimension $L=8d$. In the fixed complex polarization above, let $\gamma_1,\gamma_2$ denote the resulting eight-dimensional complex spin matrices. For an arbitrary complexified two-component tuple $z$, define

$$
D(z)=\frac{\sqrt N}{2x}
\left(\gamma_1\otimes\operatorname{ad}_{z_1}
+\gamma_2\otimes\operatorname{ad}_{z_2}\right),
\qquad
P_-(z)=\frac{D(z)^2-D(z)}2.
\tag{6}
$$

At the center (1), $D$ has eigenvalues $-1,0,1$, and $P_-(y^0)$ is the genuine negative projection of complex rank $2N^2=2k$. Away from its Pauli orbit, (6) is simply a polynomial, not an asserted spectral projection.

Let the Kramers antiunitary on this complex one-particle space be $\mathsf T=J\mathsf K$, with $J$ unitary and antisymmetric. It commutes with the real two-component field and every gauge action. Consequently $D(z)J=JD(z)^{\mathsf T}$, by complex linear extension from real tuples. The matrix

$$
B(z)=P_-(z)J
\tag{7}
$$

is complex antisymmetric and transforms as $B(gz)=V_gB(z)V_g^{\mathsf T}$ under the one-particle gauge representation $V_g$.

Let $a_j^\dagger$ be the creation operators in this fixed polarization. Define the full-Fock polynomial

$$
\boxed{
F_N(z)=\frac1{k!}
\left(\frac12\sum_{i,j=1}^{L}B(z)_{ij}
a_i^\dagger a_j^\dagger\right)^k|0\rangle.
}
\tag{8}
$$

It has degrees between $k$ and $2k$, is gauge equivariant, and depends only on the two active spatial components. At the center, $B$ is a unit symplectic form on the negative band and zero on its complement. In a symplectic orthonormal basis, (8) is the product of its $k$ pair creators. Hence it is the normalized Slater vector filling exactly that band. Choose its harmless overall phase so that

$$
F_N(y^0)=\psi_N,\qquad
F_N(gy)=U_gF_N(y),\qquad
\deg F_N\le2k.
\tag{9}
$$

The value in (9) is exact. No inversion of an overlap matrix or local choice of eigenvector phase is required.

## A coefficient norm of exponential size

The following estimate controls the entire polynomial, including all coefficients. For a complex tuple $z$, the trace normalization and the orthogonal spin matrices give

$$
\|D(z)\|_{\rm HS}^2=\frac{4N^2}{x^2}|z|^2,
\qquad
\frac12\|B(z)\|_1
\le k\left(\frac{|z|^2}{x^2}+\frac{\sqrt2|z|}{x}\right).
\tag{10}
$$

For the second inequality use $\|D^2\|_1\le\|D\|_{\rm HS}^2$, $\|D\|_1\le\sqrt{8d}\|D\|_{\rm HS}$ and $d\le N^2$.

If $s_j$ are the Takagi singular values of $B$, counted once per pair, then the squared norm of (8) is the elementary symmetric polynomial $e_k(s_1^2,\ldots)$. Since $\sqrt{e_k(s^2)}\le e_k(s)\le(\sum_js_j)^k/k!$ and $k!\ge(k/e)^k$, (10) implies

$$
\boxed{
\|F_N(z)\|
\le\left[e\left(\frac{|z|^2}{x^2}
+\frac{\sqrt2|z|}{x}\right)\right]^k
\le\left[e\left(\frac12+\frac{2|z|^2}{x^2}\right)\right]^k.
}
\tag{11}
$$

This trace-norm estimate avoids a largest-singular-value loss from rare matrix spikes.

Write $F_N=\sum_{l=k}^{2k}F_{N,l}$ and identify each homogeneous polynomial with a symmetric coefficient tensor $w_l\in\operatorname{Sym}^l(\mathcal B)\otimes\mathcal F_N$, using the real orthogonal bosonic representation $\mathcal B$. Equivariance means $w_l$ is invariant. If $Z$ is a centered circular complex Gaussian in the two active adjoint components with covariance $\kappa^{-1}I$, Wick contraction gives

$$
\mathfrak D_N(\kappa):=
\sum_{l=k}^{2k}l!\kappa^{-l}\|w_l\|^2
=\mathbb E\|F_N(Z)\|^2.
\tag{12}
$$

Here $\kappa|Z|^2$ has the gamma law with shape $2d$. Minkowski's inequality in $L^{2k}$ and its exact radial moments yield

$$
\left(\mathbb E|Z|^{4k}\right)^{1/(2k)}
=\kappa^{-1}\left((2d)_{2k}\right)^{1/(2k)}
\le\frac{4k}{\kappa}.
\tag{13}
$$

Combining (11)--(13) proves the explicit coefficient bound

$$
\boxed{
\mathfrak D_N(\kappa)
\le\left[e\left(\frac12+\frac{8k}{\kappa x^2}\right)\right]^{2k}.
}
\tag{14}
$$

In particular it costs only $e^{O(d)}$ when $\kappa/d$ is fixed and positive. Its dependence on the oscillator parameter will remain explicit.

## A rank-one lower bound for the actual diagonal

Put $R_l(y)v=\Pi_l(y^{\otimes l}\otimes v)$, with the actual invariant projection $\Pi_l$ from [the positive coherent diagonal](core-correlated-gauge-heat.md). For real $y$ and any fermion vector $v$, invariance of $w_l$ and weighted Cauchy--Schwarz give

$$
\begin{aligned}
|\langle F_N(y),v\rangle|^2
&=\left|\sum_{l=k}^{2k}
\langle w_l,R_l(y)v\rangle\right|^2\\
&\le\mathfrak D_N(\kappa)
\sum_{l=k}^{2k}\frac{\kappa^l}{l!}\|R_l(y)v\|^2.
\end{aligned}
\tag{15}
$$

Thus the positive coherent sum dominates the rank-one polynomial projector. At native time $\beta=td$ and isotropic oscillator parameter $\ell=2t\omega$, set

$$
c=\frac{\ell}{2t\sinh\ell},\qquad
\kappa=dc,\qquad
a=\frac{d\ell\coth\ell}{2t},\qquad
m_0=\left(\frac{\kappa}{2\pi}\right)^{9d/2}.
\tag{16}
$$

The continuous limit at $\ell=0$ is included. The exact physical diagonal $A(y)$ and its restriction $A_P=P_NA(y)P_N$ therefore obey

$$
\boxed{
A_P(y)\ge
\frac{m_0e^{-a|y|^2}}{\mathfrak D_N(\kappa)}
|P_NF_N(y)\rangle\langle P_NF_N(y)|.
}
\tag{17}
$$

This is a Loewner inequality for every configuration. It requires no commutation of $P_N$ with $\Phi(y)$ and no nonnegative gauge coefficient after projection. In particular,

$$
\operatorname{Tr}_{P_N\mathcal F_N}
\left(A_P(y)e^{-2td\Phi_P(y)}\right)
\ge
\frac{m_0e^{-a|y|^2}}{\mathfrak D_N(\kappa)}
\left\|e^{-td\Phi_P(y)}P_NF_N(y)\right\|^2,
\qquad \Phi_P=P_N\Phi P_N.
\tag{18}
$$

At the center, spectral Jensen and (5) give the lower norm $\sqrt{p_N}\,e^{td\widetilde G_N}$. This is the actual compressed exponential, not the projection of the uncompressed Gibbs operator.

## A full-volume compressed phase

Take the capped star body $K_N(\rho)$ of [the coherent spatial theorem](core-coherent-spatial-phase-lower.md), with volume at least half the $9d$-ball of radius $\rho$. Put

$$
R=x+\rho,\qquad
r_-=x-\rho>0,\qquad
\delta_U=2x\rho+16\rho^2,\qquad
U_+=(\sqrt u+\delta_U)^2.
\tag{19}
$$

On $y^0+K_N(\rho)$, the actual quartic potential is at most $U_+$, the radius is between $r_-$ and $R$, and the native matrix cap is $(x+16\rho)/\sqrt N$.

Apply the same polynomial center-value argument to $Z_N(y)=e^{-td\Phi_P(y)}P_NF_N(y)$. The input (11) bounds $F_N$ on the whole radius-$R$ ball by $e^{C_Rk}$, independently of the oscillator parameter. Taylor truncation of the original compressed matrix exponential to degree $M$ has error at most

$$
e^{C_Rk+tdV}\frac{(tdV)^{M+1}}{(M+1)!},
\qquad V=4\sqrt2R.
\tag{20}
$$

For sufficiently large fixed $t$, choose $M=\lceil e^2Vtd\rceil$. The total polynomial degree is $D=2k+M$, and its center-evaluation constant is $\mathcal K=\binom{9d/2+\lfloor D/2\rfloor}{\lfloor D/2\rfloor}^{2}$. The error in (20) is at most one quarter of $\sqrt{p_N}e^{td\widetilde G_N}/\sqrt{\mathcal K}$ for all sufficiently large $N$. Moreover $d^{-1}\log\mathcal K=9\log t+O(1)+o_N(1)$. The center-value inequality followed by the $L^2$ triangle inequality proves

$$
\int_{y^0+K_N(\rho)}
\|Z_N(y)\|^2dy
\ge
\frac{\operatorname{Vol}K_N(\rho)}{8\mathcal K}
p_Ne^{2td\widetilde G_N}.
\tag{21}
$$

There is no Fock-dimension factor, and no coherent Poisson tail needs truncation: the polynomial lower bound (17) already uses only finitely many bosonic degrees.

Let $\mathcal C_{N,P}(t,\ell;\Omega_N)$ be the exact compressed Golden--Thompson right side from the physical gauge-diagonal note. If its bounded gauge-invariant domain contains $y^0+K_N(\rho)$, equations (18)--(21) give

$$
\mathcal C_{N,P}
\ge
\frac{m_0\operatorname{Vol}K_N(\rho)}
{8\mathcal K\,\mathfrak D_N(\kappa)}
p_N
\exp\left[
d b_{\min}+2td(\widetilde G_N-U_+)
\right],
\tag{22}
$$

where $b_{\min}=b_+r_-^2-b_-R^2$, $b=(\ell^2-2\ell\coth\ell)/(4t)$ and $b_\pm=\max(\pm b,0)$. All factors in (22) belong to the same compressed comparison and same spatial neighborhood.

## Uniform isotropic optimization

For $t\ge1$, $c\le1/2$. Equation (14) gives, with $k/d=1+1/d$,

$$
-\frac1d\log\mathfrak D_N(dc)
\ge
\frac{2k}{d}\log c-C_x,
\qquad
C_x=\frac83\log\max\left\{1,e\left(\frac14+\frac{32}{3x^2}\right)\right\}.
\tag{23}
$$

The exact ball normalization supplies the additional $(9/2)\log c+O(1)+o_N(1)$. Keep the finite-rank coefficient $A_N=9/2+2k/d=13/2+2/d$ until after optimization. Using $\log c\ge-\ell-\log(2t)$ and $\ell\coth\ell\le\ell+1$,

$$
A_N\log c+b_{\min}
\ge
-A_N\log(2t)
+\frac{r_-^2\ell^2}{4t}
-\left(A_N+\frac{R^2}{2t}\right)\ell
-\frac{R^2}{2t}.
\tag{24}
$$

The infimum of the quadratic in $\ell\ge0$ is $-t(A_N+R^2/(2t))^2/r_-^2-R^2/(2t)$. This finite-rank step is necessary: replacing $A_N$ by its limit before taking the infimum would not justify arbitrary rank-dependent oscillator parameters.

Since $p_N\to1$ and $\widetilde G_N\to4x$, (22)--(24) prove

$$
\boxed{
\liminf_{\substack{N\to\infty\\N\ {\rm even}}}
\inf_{\ell\ge0}
\frac1d\log\mathcal C_{N,P}(t,\ell;\Omega_N)
\ge
\left[8x-2U_+-\frac{169}{4(x-\rho)^2}\right]t
-\frac{31}{2}\log t-C
}
\tag{25}
$$

for $t\ge t_0$. The constants depend on the fixed seed, window and neighborhood, not on $\ell$. Rank is taken before large time. The exponent $169/4$ comes from the actual polynomial degree and the paid coherent coefficient norm; it is not an extra independent color penalty added to the original heat trace.

## An explicit proper color window inside the core

Choose

$$
x=\frac{1999}{1000},\qquad
u=\frac{533}{200},\qquad
\rho=\frac1{100000},\qquad
a^2,b^2=\frac{x^2\pm\sqrt{x^4-2u}}2.
\tag{26}
$$

The normalized ground Casimir tends to $\mu=2-u/(2x^4)\approx1.916552$. Thus the fixed proper window

$$
P_N=\mathbf1_{[37/20,\,99/50]}
\left(\frac{C_G}{Nd}\right)
\tag{27}
$$

satisfies (4) with $\delta_N=O(d^{-1})$. Any constant color spectral projection containing this window has the same conclusion.

The neighborhood has radius at most $1.99901<2$ and native matrix cap $x+16\rho=1.99916<2$. Its full coefficient in (25) is

$$
\boxed{
\gamma_{\rm co}
=8x-2\left(\sqrt u+2x\rho+16\rho^2\right)^2
-\frac{169}{4(x-\rho)^2}
>0.0885.
}
\tag{28}
$$

Also, for even $N\ge32$,

$$
\begin{aligned}
2|y|^2U(y)
&\ge
2(x-\rho)^2
\left(\sqrt{\frac d{N^2}u}
-2x\rho-16\rho^2\right)^2\\
&>\frac{81}{4}+1+\frac4{324}
\ge\frac{81}{4}+\frac c2+\frac{c^2}{324}
\qquad(0\le c\le2).
\end{aligned}
\tag{29}
$$

The left side tends to a lower bound approximately $21.297429$, while the middle threshold is approximately $21.262346$. For explicit rational checks, $\sqrt{533/200}<1632483/10^6$ gives a lower bound greater than $0.088561$ in (28), and $\sqrt{(1023/1024)(533/200)}>1631685/10^6$ gives a lower bound greater than $21.276618$ in (29). Both square-root comparisons follow by squaring positive rationals. Thus the known scalar color--potential restriction does not exclude this neighborhood even for the full window (27). No actual source-capture or balance premise is inferred.

On any bounded gauge-invariant domain containing its gauge saturation, (25) consequently gives

$$
\liminf_{t\to\infty}\frac1t
\liminf_{\substack{N\to\infty\\N\ {\rm even}}}
\inf_{\ell\ge0}
\frac1d\log\mathcal C_{N,P}(t,\ell;\Omega_N)
\ge\gamma_{\rm co}>0.
\tag{30}
$$

## Remaining interface

The argument now retains an actual proper color projection and its noncommuting compressed exponential. It closes the previously missing diagonal-weight transfer for this explicit polynomial seed. The resulting floor excludes a small large-time certificate from the exact isotropic harmonic compressed comparison on domains containing this patch.

Three limits remain material. The domain might avoid the patch only with additional actual source information. A further balance compression or chronological heat estimate is a different object. Finally, an anisotropic reference changes the weighted coefficient norm: the isotropic budget (14) cannot simply be distributed equally among its nine frequencies. None of these possibilities is ruled out here, and no lower bound for the true physical heat or exact positive point state follows.

## Provenance

The unit entry was read in full. Accepted inputs are the exact Pauli spectrum and Kramers structure, full quasifree Casimir variance, finite sea charge traces, positive coherent physical diagonal, full-Fock linear-field bound and the capped polynomial center-value theorem. The exact Slater Casimir mean was derived with a focused helper. The symplectic pair polynomial, trace-norm coefficient estimate, Gaussian coefficient identity, compressed Loewner bound, paid compression energy, spatial extension and uniform isotropic floor are derived here. The Markdown style skill is applied. No external source, other research unit, forum, AGENTS2.md, shared metadata edit or commit is part of this derivation.
