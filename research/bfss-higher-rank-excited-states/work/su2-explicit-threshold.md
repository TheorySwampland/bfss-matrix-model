# SU(2) explicit threshold bound

Date: 2026-10-12. Status: new derivation, pending independent review. This note turns the accepted SU(2) oscillator argument into a completely explicit finite-label energy bound and therefore an explicit SU(3) breakup-threshold bound. It does not prove binding below that threshold.

## Result

Use the source normalization

$$
h_2=-\tfrac12\Delta+V+B,
\qquad V=\sum_{a<b}|x^a\wedge x^b|^2,
\qquad x\in\mathbb R^{27}.
$$

Let $e_2(\mu)=\inf\sigma(h_{2,\mu})$ in a nonzero physical ordinary Spin(9) sector. For any lower bound $m\geq0$ on $\mu_2$, define

$$
d_m=8+\max\{0,\lceil m-6\rceil\},\qquad
k_m=\max\{0,\lceil2m-6\rceil\},\qquad
A_m=(k_m+25/2)^2,
\qquad C=8\sqrt2.
\tag{1}
$$

Set $L(m)=0$ if $d_m\leq32/3$. If $d_m>32/3$, put

$$
u_m=\frac{C+\sqrt{C^2+9d_m^2}}{6d_m},\qquad
\delta_m=\tfrac12-u_m^2,\qquad
c_m=\tfrac32d_mu_m-C,
\tag{2}
$$

and

$$
\boxed{\quad L(m)=3\left(\frac{\delta_mA_mc_m^2}{4}\right)^{1/3}.
\quad}
\tag{3}
$$

Then

$$
\boxed{\qquad \mu_2\geq m\quad\Longrightarrow\quad e_2(\mu)\geq L(m).\qquad}
\tag{4}
$$

All constants in (1)–(4) are explicit. For integer $m$, the bound is positive already at $m\geq9$. The construction also proves compact resolvent and zero kernel in these sectors. The sufficient cutoff is a property of this estimate and is not claimed to be the exact confinement cutoff.

The necessary ordinary SU(3) channel condition is $\mu_2\geq\lambda_3-2$. Together with the previously derived [exact exterior threshold](su3-exterior-threshold.md), equation (4) gives

$$
\boxed{\inf\sigma_{\rm ess}(h_{3,\lambda})\geq L(\lambda_3-2),\qquad \lambda_3>4.}
\tag{5}
$$

For the [exact positive superspin threshold](superspin-exterior-threshold.md), the necessary channel condition is instead $\mu_2\geq\lambda_3$, so the corresponding bound is $L(\lambda_3)$ whenever $\lambda_3>2$. A conjugation restriction can remove channels but does not invalidate either lower bound.

## Transverse energy allocation

Write $K(\Psi)=\|\nabla\Psi\|_2^2$. For a fixed color $a$ and $x^a\ne0$, let

$$
K_a(\Psi)=\sum_{b\ne a}\int|P_{(x^a)^\perp}\nabla_{x^b}\Psi|^2,
\qquad
W_a(x)=\sum_{b\ne a}|x^a\wedge x^b|^2.
$$

The exact bookkeeping is

$$
\sum_aK_a\leq2K,\qquad \sum_aW_a=2V.
\tag{6}
$$

On the source's transverse slice, the dimension is sixteen. The oscillator with kinetic coefficient $\kappa>0$ is

$$
-\kappa\Delta_z+|x^a|^2|z|^2,
$$

and its level-$n$ energy is $2\sqrt\kappa\,|x^a|(n+8)$. Every fermion weight has first Spin(8) coordinate at most six, as derived in [su2-fermion-constant.md](su2-fermion-constant.md). The source's restriction and slice argument therefore excludes every level with $n+6<\mu_2$. Hence all remaining levels have $n\geq\max\{0,\lceil m-6\rceil\}$, and

$$
\kappa K_a+\int W_a|\Psi|^2
\geq2\sqrt\kappa\,d_m\int |x^a|\,|\Psi|^2.
$$

Sum these three inequalities, divide by two, and use (6):

$$
\kappa K+\int V|\Psi|^2
\geq\sqrt\kappa\,d_m\int\sum_a|x^a|\,|\Psi|^2.
\tag{7}
$$

This improves the source's equal averaging because it retains the actual transverse kinetic terms and the exact identity for the three partial potentials.

The same inequality holds after every orthogonal change of color basis. Average over SO(3), and define

$$
\mathcal A(X)=\frac1{4\pi}\int_{S^2}|Xv|\,d\Omega(v).
$$

The averaged sum of column lengths is $3\mathcal A(X)$. Thus

$$
\kappa K+\int V|\Psi|^2
\geq3\sqrt\kappa\,d_m\int\mathcal A(X)|\Psi|^2.
\tag{8}
$$

No differentiation of a moving color basis occurs: (7) is proved separately in each fixed basis before integrating the resulting quadratic-form inequalities. Gauge invariance is compatible with this averaging, and is not needed for the numerical inequality itself.

## Fermion cancellation and radial confinement

The exact singular-value calculation in [su2-fermion-constant.md](su2-fermion-constant.md) proves

$$
\|B(X)\|=8\sqrt2\,t(X),\qquad
t^3-|X|^2t-2s_1s_2s_3=0,
$$

where $t$ is the largest root and $s_i$ are the three singular values. The same note proves the sharp sphere-average inequality

$$
\mathcal A(X)\geq\frac{t(X)}2\geq\frac{|X|}2.
\tag{9}
$$

In particular, $B(X)\geq-16\sqrt2\,\mathcal A(X)$. Combining this with (8), and reserving $\delta=1/2-\kappa>0$ of the kinetic form, gives

$$
q_2(\Psi)\geq\delta K(\Psi)
+\bigl(3\sqrt\kappa\,d_m-16\sqrt2\bigr)
\int\mathcal A(X)|\Psi|^2.
\tag{10}
$$

Whenever the displayed linear coefficient is positive, equation (9) yields

$$
q_2(\Psi)\geq\delta K(\Psi)+c\int |X|\,|\Psi|^2,
\qquad c=\tfrac32\sqrt\kappa\,d_m-8\sqrt2>0.
\tag{11}
$$

Such a $\kappa<1/2$ exists exactly when $d_m>32/3$. The source's form-core closure argument applies unchanged. It gives global $H^1$ control and the first position moment, hence a compact form-domain embedding. Equation (11) also excludes a zero mode in the sector.

## Full spherical degree

The inverse-square estimate is stronger if one uses the full sphere in $\mathbb R^{27}$ instead of only the Spin(9) Casimir. On homogeneous spherical harmonics of degree $k$, the largest eigenvalue of the two-plane Cartan generator $H_1+H_2$ is at most $k$. This follows because each coordinate factor has maximum eigenvalue one, and harmonic projection commutes with rotations.

The largest eigenvalue of $H_1+H_2$ on the complete fermion module is exactly six: each $\mathcal F_{16}=44\oplus84\oplus128$ factor contributes at most two. Therefore a degree-$k$ harmonic tensored with the fermions can contain total type $\mu$ only if

$$
\mu_1+\mu_2\leq k+6.
$$

Since $\mu_1\geq\mu_2\geq m$, only $k\geq k_m$ in (1) can occur. The spherical eigenvalue is $k(k+25)$. The radial Hardy inequality in dimension 27 adds $25^2/4$, giving

$$
\boxed{K(\Psi)\geq A_m\int|X|^{-2}|\Psi|^2.}
\tag{12}
$$

For clarity, this is a bound on the complete Euclidean kinetic form. The Hardy contribution is not charged a second time elsewhere in the argument. It applies to the entire reserved term $\delta K$ in (11).

For a known individual type, (12) can be strengthened by replacing $k_m$ with $\max\{0,\lceil\mu_1+\mu_2-6\rceil\}$ while retaining the corresponding transverse level cutoff from $\mu_2$.

## Optimization

Equations (11) and (12) imply

$$
e_2(\mu)\geq\inf_{r>0}\left(\frac{\delta A_m}{r^2}+cr\right)
=3\left(\frac{\delta A_mc^2}{4}\right)^{1/3}.
\tag{13}
$$

It remains to maximize $\delta c^2$. Set $u=\sqrt\kappa$, $a=3d_m/2$, and $C=8\sqrt2$. On the admissible interval $C/a<u<1/\sqrt2$, this product is

$$
(1/2-u^2)(au-C)^2.
$$

Its unique interior maximizer satisfies $2au^2-Cu-a/2=0$, which is exactly $u_m$ in (2). The positivity condition puts $u_m$ strictly inside the admissible interval. Equations (2)–(4) follow.

## Concrete comparison

For the candidate ordinary family

$$
\lambda_n=(2n+16,2n,2n,0),\qquad n\geq3,
$$

the necessary channel condition gives $m=2n-2$. Selected explicit values are:

| $n$ | $m$ | $L(m)$ | $3(m^2/2)^{2/3}$ |
|---:|---:|---:|---:|
| 3 | 4 | 0 | 12 |
| 4 | 6 | 0 | 20.6049 |
| 5 | 8 | 0 | 30.2381 |
| 6 | 10 | 5.35062 | 40.7163 |
| 7 | 12 | 13.8561 | 51.9210 |
| 10 | 18 | 42.4246 | 89.1520 |
| 25 | 48 | 232.633 | 329.678 |
| 100 | 198 | 1739.83 | 2181.00 |

The last column is the exact two-row classical function $F(m,m,0)$, used only as a scale for comparison; it is not itself asserted to be a finite-label quantum lower bound.

As $m\to\infty$,

$$
L(m)=3\left(\frac9{64}\right)^{1/3}m^{4/3}+O(m^{1/3})
=1.560062867\ldots\,m^{4/3}+O(m^{1/3}).
\tag{14}
$$

The previously derived [sharp semiclassical threshold](su2-semiclassical-lower.md) has coefficient $3\,2^{-2/3}=1.889881575\ldots$ in this two-row regime. Thus this fully explicit estimate retains the fraction

$$
\left(\frac9{16}\right)^{1/3}=0.825481812\ldots
$$

of the sharp leading threshold. A trial whose leading energy lies between these coefficients cannot be certified by this estimate, even at arbitrarily large labels. Improving finite constants alone would not remove that leading coefficient gap.

For the separate constant-fermion seed of ordinary type $\lambda=(8,8,8,0)$, the necessary channel lower bound is $m=6$. Here $d_m=8\leq32/3$, so (3) gives zero. The failure is exact within this lower-bound method: there is no kinetic allocation $0<\kappa<1/2$ for which the linear coefficient in (10) becomes positive. The [joint oscillator calculation](su2-low-label-cancellation.md) further identifies the explicit inverse-square loss that defeats the next fixed-slice refinement. The channel upper bound below supplies a stronger, independent diagnosis for the proposed Rayleigh quotient near 69.

## Finite seed channel comparison

The [extremal physical fermion seed](extremal-fermion-seed.md) at SU(2) is a constant gauge-invariant highest vector $s_2$ of type $(3,3,3,0)$. Let

$$
z_j^a=x_{2j-1}^a+i x_{2j}^a,
\qquad j=1,2,3,\quad a=1,2,3,
$$

and denote by $Z_2$ the first two rows of $Z=(z_j^a)$. The nonzero gauge-invariant holomorphic polynomial

$$
P(X)=\det(Z_2Z_2^t)^2
$$

has degree eight and highest Spin(9) weight $(4,4,0,0)$. Indeed, its Gram determinant is a color SO(3) invariant and transforms with the square determinant character under the first two complex rows; squaring gives the stated weight. Therefore

$$
\psi_\omega(X)=c_\omega P(X)e^{-\omega|X|^2/2}s_2
$$

is a normalized physical highest vector of ordinary SU(2) type $\mu=(7,7,3,0)$.

The relative Clifford module contains the three-form type $(1,1,1,0)$, so $V_\mu\otimes\mathcal F_{16}$ contains its Cartan constituent $\kappa=(8,8,4,0)$. Both $\kappa$ and the target $\lambda=(8,8,8,0)$ restrict to the Spin(8) type $\nu=(8,8,4,0)$. Frobenius reciprocity therefore makes this an allowed $2+1$ channel for the ordinary target. This uses only a necessary coupling construction, not a guessed internal ground state.

For a homogeneous harmonic polynomial of degree $k$ in dimension 27,

$$
\langle T\rangle=\frac{27+2k}{4}\omega,
\qquad
\langle|X|^4\rangle=\frac{(k+27/2)(k+29/2)}{\omega^2}.
\tag{15}
$$

The first equality follows from the exact oscillator eigenvalue and radial moment. The second is direct radial Gaussian integration, independent of the angular polynomial. If $q_i$ are the eigenvalues of $X^tX$, then

$$
V=\sum_{i<j}q_iq_j\leq\frac13\left(\sum_iq_i\right)^2
=\frac{|X|^4}{3}.
\tag{16}
$$

The Yukawa expectation vanishes by spatial parity. With $k=8$, equations (15)–(16) give

$$
\tau_{(8,8,8,0)}\leq e_2(7,7,3,0)
\leq\inf_{\omega>0}\left(\frac{43}{4}\omega+\frac{645}{4\omega^2}\right)
=\boxed{50.1041241585\ldots}.
\tag{17}
$$

As a simpler coupling check, the polynomial $D=\det Z$ has degree three and highest weight $(1,1,1,0)$. The state $D^4e^{-\omega|X|^2/2}s_2$ has type $(7,7,7,0)$ and couples directly with the relative three-form to $(8,8,8,0)$ at relative orbital degree zero. Its degree is twelve, so the same estimates give the weaker but already sufficient bound

$$
\tau_{(8,8,8,0)}\leq
\inf_{\omega>0}\left(\frac{51}{4}\omega+\frac{901}{4\omega^2}\right)
=62.7571164741\ldots.
\tag{18}
$$

The degree-eight construction also admits an explicit internal two-state improvement. Write $f=\psi_\omega$ and $g=Bf/\|Bf\|$. The seed identity gives

$$
\|Bf\|^2=8\left\langle\sum_{j=1}^3\sum_{a=1}^3|z_j^a|^2\right\rangle
=\frac{136}{\omega}.
$$

Indeed, $P$ uses the first two complex spatial rows, containing twelve real coordinates. Their radial second moment is $(8+12/2)/\omega=14/\omega$; the third complex row contributes $3/\omega$. The same seed identity makes $PBs_2$ holomorphic of degree nine. Thus $f,g$ are orthonormal physical vectors of the same exact type, with kinetic coefficients $43/4$ and $45/4$. Parity makes the diagonal Yukawa and off-diagonal scalar terms zero.

The [exact two-row Gaussian moment](gaussian-moment.md), specialized to $d=3$, two active complex rows, and determinant power two, improves the coarse bound (16). Split $V=W_a+W_c+W_p$ into pairs of active real rows, mixed pairs, and pairs of passive real rows. Then

$$
\omega^2\langle W_a\rangle=49,\qquad
\omega^2\langle W_c\rangle=70,\qquad
\omega^2\langle W_p\rangle=15,
\qquad
\langle f,Vf\rangle=\frac{134}{\omega^2}.
$$

For the Yukawa image, define

$$
\rho_a=\sum_{j=1}^2\sum_a|z_j^a|^2,\qquad
\rho_3=\sum_a|z_3^a|^2,\qquad
\rho_p=\sum_{I=5}^9\sum_a(x_I^a)^2.
$$

The active radial gamma shape is $K=14$. The degrees of $W_a,W_c,W_p$ in the active variables are four, two, and zero, respectively. Radial insertion therefore gives

$$
\omega^3\langle V\rho_a\rangle
=(K+2)49+(K+1)70+K15=2044.
$$

The passive variables contain fifteen real coordinates and have radial gamma shape $15/2$. Their degrees in the same three terms are zero, two, and four, so

$$
\omega^3\langle V\rho_p\rangle
=\tfrac{15}{2}(49+70+15)+70+2\cdot15=1105.
$$

The third complex row is two of the five equivalent passive real rows. Passive rotation invariance consequently gives

$$
\langle V\rho_3\rangle=\tfrac25\langle V\rho_p\rangle
=\frac{442}{\omega^3}.
$$

Since $\|B(X)s_2\|^2=8(\rho_a+\rho_3)$ and $V$ is scalar, the normalized Yukawa image has exact potential expectation

$$
\langle g,Vg\rangle
=\frac{\langle V(\rho_a+\rho_3)\rangle}{\langle\rho_a+\rho_3\rangle}
=\frac{2044+442}{17\omega^2}
=\frac{2486}{17\omega^2}.
$$

Thus the exact compressed Hamiltonian, rather than a radial upper comparison, is

$$
M(\omega)=
\begin{pmatrix}
\frac{43}{4}\omega+\frac{134}{\omega^2}&\sqrt{136/\omega}\\
\sqrt{136/\omega}&\frac{45}{4}\omega+\frac{2486}{17\omega^2}
\end{pmatrix}.
$$

At the convenient exact width $\omega=3$,

$$
M(3)=\frac1{612}
\begin{pmatrix}
28849&408\sqrt{102}\\
408\sqrt{102}&30599
\end{pmatrix}.
$$

Its least eigenvalue is $(29724-\sqrt{17744953})/612$. A corresponding coefficient vector is $(408\sqrt{102},875-\sqrt{17744953})$, to be normalized in $\mathbb C^2$. This gives an explicit internal trial and the exact threshold upper bound

$$
\boxed{\qquad
\tau_{(8,8,8,0)}\leq
\frac{29724-\sqrt{17744953}}{612}
=41.6854969358\ldots.
\qquad}
\tag{19}
$$

This also gives a rigorous comparison with the entire proposed degree-zero/one SU(3) Gaussian two-state family, without relying on numerical minimization. Its exact matrix has

$$
a=18\omega+216\omega^{-2},\quad
d=18.5\omega+228\omega^{-2}>a,\quad
b=\sqrt{288/\omega}.
$$

Its least eigenvalue is at least $a-b$. Moreover,

$$
a\sqrt\omega=18\omega^{3/2}+216\omega^{-3/2}
\geq2\sqrt{18\cdot216},
\qquad \frac ba\leq\frac1{\sqrt{54}}.
$$

Since $\inf_\omega a=54\sqrt[3]3$, every state in every member of that two-dimensional family has Rayleigh quotient at least

$$
\boxed{\quad(54-3\sqrt6)\sqrt[3]3
=67.2831502096\ldots>
\frac{29724-\sqrt{17744953}}{612}
\geq\tau_{(8,8,8,0)}.\quad}
\tag{20}
$$

Thus this particular Gaussian two-state SU(3) family cannot establish binding below the target's essential threshold. This is a finite-label coefficient comparison, independent of the lower-bound method's failure at $m=6$. It does not rule out a better SU(3) trial or a genuine bound state in the same sector. Equations (17)–(20) concern the ordinary sector without an additional prescribed conjugation sign.

The subsequent [three-state internal certificate](su2-krylov-trial.md) strengthens the threshold upper bound to $\tau_{(8,8,8,0)}\le57977197/1505844=38.501462966947\ldots$. It uses the same admitted internal type $(7,7,3,0)$, adds $B^2f$ to the trial, and controls its nonharmonic kinetic term by Fischer decomposition. This improvement does not change the lower-bound formula $L(m)$ or supply a useful numerical lower bound at $m=6$.
