# Actual Casimir resolution and coupled Gauss heat

**Batch 90 continuation.** The [collective color-angle theorem](core-color-window-kinetic-heat.md) improves this exact joint character beyond its independent pair maximum. Circle packing and a finite weighted graph argument give an explicit deficit $D_N=0.1624858513\ldots\,N^2-O(N)$ uniformly in oscillator fugacity. The gain applies to actual physical kinetic heat and enters the retained interacting trace interface with its proper Hölder coefficient.

A continuous constant-fiber Casimir frame resolves every actual native form vector into shrinking relative Casimir bands with exact Gram and an additive error below mass order. The proof uses the true finite Yukawa bandwidth twice; it does not estimate a charge commutator by its first-order norm. Scalar source masks, joint support and all auxiliary factors are unchanged. The resulting band count can retain the joint Casimir--Yukawa trace without the additional fermionic Schatten split.

A separate exact color-character calculation improves the physical free kinetic trace. Keeping the bosonic and fermionic characters in the same Weyl integral reduces the leading small-time logarithmic coefficient from nine to eight. Both results are genuine native inputs, but neither gives a negative complete interacting exponent or exact positive point-spectrum atoms. These sixty-seventh-batch derivations are pending independent review.

## Native setting

Use the full physical normalization from [native Casimir dynamics](core-casimir-native-dynamics.md):

$$
d=N^2-1,\qquad n=9d,\qquad h=d^{-1},\qquad
H_\Omega=K_\Omega+2U+2\Phi,\qquad
K_\Omega=-h^2\Delta_\Omega^D,\qquad m_N=hN^{-4/3}.
\tag{1}
$$

The gauge-invariant native domain $\Omega\subset B_R$ is bounded. Its physical form is the restriction of the canonical form to supported physical $H^1$ vectors, hence is nonnegative. The full Clifford module is retained, with both parities and all Spin(9) types. The operator in (1) is twice the ordinary native Hamiltonian. The potential is bounded at each rank, and the accepted full Yukawa estimate gives $\sup_\Omega\|\Phi\|\le C_R$ uniformly in rank.

Let $C_F$ be the actual fermion color Casimir and define the normalized constant fiber operator

$$
A_N=N^{-3}C_F,\qquad
0\le A_N\le24d/N^2<24.
\tag{2}
$$

The upper bound follows from the accepted highest-weight bound by $16\varrho$. The actual Yukawa matrix has Casimir bandwidth $34N$. In the normalization (2), this means

$$
\mathbf1_I(A_N)\Phi(y)\mathbf1_J(A_N)=0
\quad\hbox{if }\operatorname{dist}(I,J)>b_N,
\qquad b_N=34N^{-2}.
\tag{3}
$$

This is the full matrix bandwidth, including multiplicities. It is not a frequency cutoff on the physical state. The scalar kinetic and quartic terms commute with $A_N$.

## A second-order bandwidth estimate

For a finite-dimensional self-adjoint $A$ and a bounded operator $V$ with spectral bandwidth $b$, consider $F(t)=e^{itA}Ve^{-itA}$. Every frequency of this finite operator-valued Fourier sum lies in $[-b,b]$.

Choose a fixed smooth compactly supported function $\chi$ equal to one on $[-1,1]$, and let $k$ be its inverse Fourier transform. Convolution with $k_b(t)=bk(bt)$ fixes $F$. Differentiating the convolution twice therefore gives

$$
\|[A,[A,V]]\|=\|F''(0)\|
\le\|k_b''\|_1\sup_t\|F(t)\|
=C_\chi b^2\|V\|.
\tag{4}
$$

This proof is a direct finite Fourier calculation; its constant does not depend on the fiber dimension or on the number of spectral intervals. The limiting case $b=0$ is immediate. Applying (4) to (3) gives

$$
\sup_{y\in\Omega}
\|[A_N,[A_N,\Phi(y)]]\|
\le C_RN^{-4}.
\tag{5}
$$

## An exact continuous Casimir frame

Fix a real $g\in C_c^\infty((-1,1))$ with $\int g^2=1$. For $0<w\le1$ and $s\in\mathbb R$, put

$$
F_{s,w}=w^{-1/2}g\bigl((A_N-s)/w\bigr),\qquad
P_{s,w}=\mathbf1_{[s-w,s+w]}(A_N).
\tag{6}
$$

These are constant fermion operators. They commute with every scalar source multiplier, preserve the physical native form domain, and satisfy

$$
P_{s,w}F_{s,w}=F_{s,w},\qquad
\int_\mathbb R F_{s,w}^2\,ds=I.
\tag{7}
$$

Only $s\in[-w,24+w]$ contributes. No artificial projection acts on the original input before this actual analysis map.

To quantify its energy, let $\widehat g(t)=\int e^{-itx}g(x)\,dx$. Plancherel gives an even probability measure

$$
d\mu_g(t)=\frac{|\widehat g(t)|^2}{2\pi}\,dt,
\qquad \int t^2\,d\mu_g(t)=\|g'\|_2^2.
\tag{8}
$$

Evaluating the matrix entries in an $A_N$ eigenbasis proves the exact identity

$$
\mathcal P_w(V):=\int F_{s,w}VF_{s,w}\,ds
=\int e^{itA_N/w}Ve^{-itA_N/w}\,d\mu_g(t).
\tag{9}
$$

The even measure cancels the first-order term. The integral remainder in the two unitary conjugations gives

$$
\|\mathcal P_w(V)-V\|
\le\frac{\|g'\|_2^2}{2w^2}
\|[A_N,[A_N,V]]\|.
\tag{10}
$$

This is why the second bandwidth power is available. A first-order estimate would give the wrong mass-scale range.

The kinetic and scalar potential contributions in (7) are exact. Thus for every actual physical form vector $u$,

$$
\begin{aligned}
\int\|F_{s,w}u\|^2\,ds&=\|u\|^2,\\
\left|\int q_{H_\Omega}[F_{s,w}u]\,ds-q_{H_\Omega}[u]\right|
&\le\varepsilon_{N,w}\|u\|^2,
\qquad \varepsilon_{N,w}=C_RN^{-4}w^{-2}.
\end{aligned}
\tag{11}
$$

The same equality holds for original-space matrix Grams after summing any preceding analysis row. It requires neither a native low spectral projection nor prior Casimir concentration. In particular,

$$
w=N^{-\alpha},\qquad 0<\alpha<\frac13
\quad\Longrightarrow\quad
\varepsilon_{N,w}=o(m_N).
\tag{12}
$$

This gives a genuine shrinking Casimir resolution with leading energy factor one and zero original Gram loss. The true output can be combined with the earlier constant high-Casimir filter or projection because these commute with every $F_{s,w}$.

If the original supported row satisfies $Y_\ell\Pi Y_\ell^*\le b_\ell W_\ell^2$ with scalar $W_\ell$, its new density obeys

$$
(F_{s,w}Y_\ell)\Pi(F_{s,w}Y_\ell)^*
\le b_\ell W_\ell^2F_{s,w}^2
\le b_\ell w^{-1}\|g\|_\infty^2W_\ell^2P_{s,w}.
\tag{13}
$$

The integrated additional envelope is at most $(24/w+2)\|g\|_\infty^2$. Its logarithm is $O(\log N)$ on (12). Every ordinary auxiliary child, center and shifted matrix mask remains. On a parent-to-own-rank family with surviving rank comparable to $N$, the accepted exact dilation transfers (11)--(13) with uniform constants; no additional physical-space localization is introduced.

## A band count on the original space

Let $H_{s,w}$ be the restriction of the original native form to the physical $P_{s,w}$-valued space. It is nonnegative. It is not obtained by assuming that $P_{s,w}$ commutes with $H_\Omega$.

For $\Pi_E=\mathbf1_{[0,E]}(H_\Omega)$, use the actual densities $\rho_s=F_{s,w}\Pi_EF_{s,w}$. Equations (11) and (13), followed by the positive-part spectral inequality, imply for $L>E+\varepsilon_{N,w}$

$$
\begin{aligned}
(L-E-\varepsilon_{N,w})\operatorname{rank}\Pi_E
&\le\int\operatorname{Tr}[(L-H_{s,w})_+\rho_s]\,ds\\
&\le w^{-1}\|g\|_\infty^2
\int_{-w}^{24+w}\operatorname{Tr}(L-H_{s,w})_+\,ds.
\end{aligned}
\tag{14}
$$

Consequently, for every $\beta>0$,

$$
\operatorname{rank}\Pi_E
\le\frac{\|g\|_\infty^2e^{\beta L-1}}
{w\beta(L-E-\varepsilon_{N,w})}
\int_{-w}^{24+w}\operatorname{Tr}e^{-\beta H_{s,w}}\,ds.
\tag{15}
$$

At $E\asymp m_N$, $L=2(E+\varepsilon_{N,w})$ and $\beta\asymp N^2$, the prefactor outside the integral has only polynomial rank growth. The corresponding statement for an existing original Gram lower bound $a_*$ keeps $La_*-E_Ym_N$ in the denominator, with the small error from (11); it does not reset the original Gram to one.

## A joint band heat interface

Use the actual allocated kinetic comparison from [full Casimir heat](core-orbit-casimir-heat.md):

$$
H_\Omega\ge\kappa K_\Omega+g_{N,R}+f_N(C_F)+2U+2\Phi,
\qquad 0<\kappa<1.
\tag{16}
$$

Here $f_N\ge0$ is increasing. Any orbit component still requires its real quadratic-radius cap. Define $c_s^-=N^3\max\{0,s-w\}$. On the actual band, the scalar lower floor $f_N(c_s^-)$ is valid. Ordinary native Golden--Thompson, the positive physical kinetic diagonal and the same spatial Hölder argument as in the accepted heat interface give

$$
\begin{aligned}
\operatorname{Tr}e^{-\beta H_{s,w}}
\le{}&e^{-\beta[g_{N,R}+f_N(c_s^-)]}
Z_{G,s,w}(\kappa\beta)^{1-1/q}\\
&\times\left[
k_{\kappa\beta}\int_\Omega e^{-2q\beta U(y)}
\operatorname{Tr}_{\mathcal F_N}
\bigl(P_{s,w}e^{-2q\beta\Phi(y)}\bigr)\,dy
\right]^{1/q},\qquad q\ge1,
\end{aligned}
\tag{17}
$$

where $Z_{G,s,w}$ is the actual physical free kinetic trace on the $P_{s,w}$-valued space and $k_t=(4\pi th^2)^{-n/2}$. The compressed fiber exponential is bounded by the displayed trace through scalar Jensen in its eigenvectors, exactly as in [supported native localization](core-low-capacity-localization.md). No operator-convexity assertion for the exponential is used.

Equation (17) retains the joint band--Yukawa trace without a fermionic Schatten parameter $p$. It has the real costs of (14)--(16). It is not a new weighted Golden--Thompson claim and does not supply an estimate for that joint trace by itself. In the purely spherical allocation, $f_N(N^3s)$ has uniformly bounded derivative on $0\le s\le24$ at fixed $R$. Its variation across a band is $O_R(w)$, so freezing this scalar cost changes a $\beta\asymp N^2$ exponent by only $o(N^2)$ on (12).

## Coupled physical oscillator character

The full physical free kinetic trace has a new bound that can be inserted in (17), or in the preceding full-module heat comparisons. Set $0<r<1$ and let

$$
\mathcal Z_N(r)=
\int_{SU(N)}\det(1+\operatorname{Ad}_g)^8
\det(1-r\operatorname{Ad}_g)^{-9}\,dg.
\tag{18}
$$

The first factor is the full fermion character. The second is the character of the nine-adjoint bosonic polynomial Fock space. Character averaging counts all Gauss singlets, including matching nontrivial bosonic and fermionic types. Since the integrand depends only on the adjoint action, its normalized $SU(N)$ and $U(N)$ integrals agree.

In the Weyl formula put $x_{ij}=4\sin^2((\theta_i-\theta_j)/2)$ and $a=(1-r)^2$. The exact integrand, including the Weyl Vandermonde, is

$$
\mathcal Z_N(r)=
\frac{2^{8(N-1)}}{N!(1-r)^{9(N-1)}}
\int_{[0,2\pi]^N}
\prod_{i<j}\frac{x_{ij}(4-x_{ij})^8}{(a+rx_{ij})^9}
\prod_{i=1}^N\frac{d\theta_i}{2\pi}.
\tag{19}
$$

This keeps the two characters together. Estimating the bosonic character by its identity value before this integration loses the improvement below.

For $0\le x\le4$, logarithmic differentiation gives a unique maximum at

$$
x_* =\frac{4a}{9a+32r},\qquad
\max_{0\le x\le4}\frac{x(4-x)^8}{(a+rx)^9}
=\frac{K_*}{(1-r)^{16}(1+r)^2},
\qquad K_* =\frac{2^{42}}{9^9}.
\tag{20}
$$

Indeed the derivative has numerator $4a-(9a+32r)x$, and substitution uses $a+4r=(1+r)^2$. Thus, with $M=N(N-1)/2$,

$$
\boxed{
\mathcal Z_N(r)\le
\frac{2^{8(N-1)}}{N!(1-r)^{9(N-1)}}
\left[\frac{K_*}{(1-r)^{16}(1+r)^2}\right]^M.
}
\tag{21}
$$

This is a finite-rank bound for the complete physical oscillator character. It does not assume that all the angle differences can simultaneously attain the individual maximizing value. Taking a product of their individual upper bounds is sufficient.

## Native kinetic bound

For the full-space oscillator $K+\omega^2|y|^2$, the physical heat trace is $e^{-n\ell/2}\mathcal Z_N(e^{-\ell})$, where $\ell=2\beta h\omega$. Restricting this oscillator to $\Omega\subset B_R$, then enlarging its domain to the whole space, proves

$$
Z_G(\beta)=\operatorname{Tr}_{\rm phys}e^{-\beta K_\Omega}
\le\exp\left(\frac{R^2\ell^2}{4\beta h^2}-\frac{n\ell}{2}\right)
\mathcal Z_N(e^{-\ell}),\qquad \ell>0.
\tag{22}
$$

These are min--max comparisons of semibounded forms. The physical oscillator includes the original complete fermion representation and has the same Gauss action as the native kinetic operator. No Dirichlet boundary regularity is required.

At $\beta=td$, with fixed positive $t,R,\ell$, equations (21)--(22) give

$$
\log Z_G(td)\le d S_{G,\mathrm{joint}}(t,\ell;R)+O(N\log N),
\tag{23}
$$

$$
\boxed{\begin{aligned}
S_{G,\mathrm{joint}}(t,\ell;R)
={}&\frac{R^2\ell^2}{4t}-\frac92\ell
+21\log2-\frac92\log9\\
&-8\log(1-e^{-\ell})-\log(1+e^{-\ell}).
\end{aligned}}
\tag{24}
$$

The earlier singlet-character bound $S_G$ remains valid. For the same parameters the exact difference of the leading exponents is

$$
S_{G,\mathrm{joint}}-S_G
=A_*+\log\tanh(\ell/2),
\qquad A_*=13\log2-\frac92\log9+\frac{31}{25}>0.
\tag{25}
$$

Thus the new estimate is strictly stronger whenever $\tanh(\ell/2)<e^{-A_*}$. One may use the minimum of the two proved bounds, and then optimize $\ell$. This improves the genuine kinetic factor; it is not an additional entropy penalty subtracted from an unchanged factor.

The change of logarithmic order is explicit. Let $t/R^2\to0$. Substituting $\ell=4\sqrt t/R$ in (24) gives

$$
S_{G,\mathrm{joint}}
\le4\log(R^2/t)+4+4\log2-9\log3+o(1).
\tag{26}
$$

The linear terms in $\ell$ cancel. The preceding estimate had coefficient $9/2$ in front of $\log(R^2/t)$. Formula (26) therefore records a leading color-orbit entropy saving. It is not a statement about the exact small-time heat asymptotic on every possibly singular native domain.

The band trace in (17) satisfies $Z_{G,s,w}\le Z_G$ because the constant Casimir projection commutes with the kinetic operator. Equations (21)--(26) hence supply a uniform legitimate bound for it. Actual band character estimates can be sharper; no positivity of a truncated fermion character is assumed here.

## Scope and next step

The frame (6) gives actual mass-compatible Casimir localization, exact Gram and controlled density before a band heat estimate is used. The character bound (21) gives an independent strict improvement of the full physical kinetic trace. Both can be combined with the genuine source weights and auxiliary forms from the supported-row constructions.

They do not close the large-radius interacting problem. In particular, on the complete fermion space the spherical Casimir cost is at most $C/R^2$, while a classical Yukawa phase can have a negative direction of order $R$. Retaining the exact joint trace in (17), or avoiding the previous Schatten split, does not by itself supply the missing transverse quantum zero-point energy. A sharp band or a real source mask might remove such regions, but their occupation cannot be inferred from these heat inequalities alone.

The exact own-unit entry was read in full. The full representation, highest-weight bound, actual bandwidth, physical form nonnegativity and existing native heat interfaces are accepted own-unit inputs used at their stated scope. The second-order Fourier bound, exact Casimir frame and coupled Weyl-integrand estimate are derived here. No numerical research experiment, other research unit or independent audit of unchanged proofs was used in this note.

## Sixty-eighth-batch continuation

The [sixty-eighth-batch quantum transport theorem](core-casimir-quantum-transport.md) extends the same actual bandwidth to the full heat semigroup. At inverse mass time the padded quantum-band integral approximates it in operator norm for the same $0<\alpha<1/3$ width range. The full source covariance enters the original-space count; a useful band quantum capacity remains open.
