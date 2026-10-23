# Free quartic holonomy mean

The exact free twisted quartic mean is a smooth three-angle kernel:

\[
\boxed{
v_{N,q}(U)=\langle V\rangle_U
=9\left[\frac1N\sum_{i=1}^N
\left(\sum_{j=1}^Np_q(\theta_i-\theta_j)\right)^2
-p_q(0)^2\right],
\qquad
p_q(u)=\frac{1-q^2}{1-2q\cos u+q^2}.
}
\tag{1}
\]

For the actual free singlet holonomy law, it satisfies

\[
\boxed{
\operatorname{Var}_{\mu_{N,q}}(v_{N,q})
\le C_V q^2N^2,
\qquad N\ge2,\quad 0\le q\le1/32,
}
\tag{2}
\]

with an explicit rank-independent constant given below. The factor \(q^2\) records that the twisted mean is constant at zero boson occupation.

The same smooth kernel also gives the physical mixed covariance bound \(\left|\operatorname{Cov}_{\rho_q}(C_{\mathrm F},V)\right|\le CqN^3\) on this interval, by exact transfer of the bosonic gauge Casimir to a group Laplacian.

The [entry](../ENTRY.md) was read in full. The free normalization is that of [free interaction coefficient](free-interaction-coefficient.md); the positive conditional position law is the same one used there. The actual holonomy variance inequality is [free angular clustering](free-angular-clustering.md). These deductions have not undergone independent review.

## Traceless position covariance

Use nine traceless Hermitian matrix coordinates with

\[
Y_I^a=\frac{a_{Ia}+a_{Ia}^{\dagger}}{\sqrt{2N}},
\qquad
V=-\frac N4\sum_{I,J=1}^9
\operatorname{Tr}[Y_I,Y_J]^2.
\tag{3}
\]

At fixed diagonal holonomy \(U=\operatorname{diag}(e^{i\theta_1},\ldots,e^{i\theta_N})\), the normalized twisted position distribution is a positive centered Gaussian, independently in \(I\). Put

\[
k_{ij}=\frac1{2N}p_q(\theta_i-\theta_j),
\qquad
k_0=k_{ii}=\frac1{2N}\frac{1+q}{1-q}.
\tag{4}
\]

The matrix-entry covariance is

\[
\boxed{
\langle(Y_I)_{ij}(Y_J)_{kl}\rangle_U
=\delta_{IJ}
\left[
k_{ij}\delta_{il}\delta_{jk}
-\frac{k_0}{N}\delta_{ij}\delta_{kl}
\right].
}
\tag{5}
\]

The second term is the traceless diagonal correction. The diagonal Cartan covariance is \(k_0(1-\mathbf1\mathbf1^{\mathsf T}/N)\); each off-diagonal real root plane has scalar covariance \(k_{ij}=k_{ji}\). Thus (5) is precisely the matrix-entry form of

\[
K_U=\frac{1-q^2}{2N}
(1-qR)^{-1}(1-qR^{\mathsf T})^{-1},
\qquad R=\operatorname{Ad}U.
\]

## Wick contraction

Let \(X,Y\) be two distinct matrix flavors and set

\[
s_i=\sum_j k_{ij}.
\]

Independence and (5) give

\[
\begin{aligned}
\langle\operatorname{Tr}X^2Y^2\rangle_U
&=\sum_i\left(s_i-\frac{k_0}{N}\right)^2,\\
\langle\operatorname{Tr}XYXY\rangle_U
&=Nk_0^2-\frac{2k_0}{N}\sum_i s_i+\frac{k_0^2}{N}.
\end{aligned}
\tag{6}
\]

For the first line, \(\langle X^2\rangle_{ik}=\delta_{ik}(s_i-k_0/N)\), and likewise for \(Y\). In the second line, the two uncorrected covariance terms force all four cyclic indices equal, giving \(Nk_0^2\); the two single traceless corrections give the displayed sum, and the double correction gives \(k_0^2/N\).

The traceless corrections therefore cancel in the difference:

\[
\langle\operatorname{Tr}X^2Y^2-\operatorname{Tr}XYXY\rangle_U
=\sum_i s_i^2-Nk_0^2.
\tag{7}
\]

Since \(\operatorname{Tr}[X,Y]^2=2\operatorname{Tr}(XYXY-X^2Y^2)\), and there are \(72\) ordered distinct flavor pairs in (3),

\[
v_{N,q}(U)
=36N\left(\sum_i s_i^2-Nk_0^2\right).
\tag{8}
\]

Writing

\[
r_i=\sum_j p_q(\theta_i-\theta_j),
\qquad
P_q=p_q(0)=\frac{1+q}{1-q},
\]

turns (8) into (1). At \(q=0\), \(r_i=N\) and \(P_q=1\), so

\[
v_{N,0}=9(N^2-1).
\tag{9}
\]

As a further direct check,

\[
\left.\partial_qv_{N,q}(U)\right|_{q=0}
=36\left(|\operatorname{Tr}U|^2-1\right).
\tag{10}
\]

## Pointwise size and gradient

The scalar kernel obeys

\[
P_q^{-1}\le p_q(u)\le P_q,
\qquad
|p_q'(u)|
\le\frac{2q(1+q)}{(1-q)^3}.
\tag{11}
\]

Since \(r_i\le NP_q\), equation (1) gives the upper bound below. For the lower bound, use \(r_i\ge P_q+(N-1)/P_q\). The result is

\[
9(N^2-1)P_q^{-2}
\le v_{N,q}(U)
\le9(N^2-1)P_q^2,
\tag{12}
\]

and hence

\[
\boxed{
|v_{N,q}(U)-9(N^2-1)|
\le\frac{36q(N^2-1)}{(1-q)^2}.
}
\tag{13}
\]

Differentiating the row sums in (1), and using that \(p_q'\) is odd, yields the exact derivative

\[
\boxed{
\partial_{\theta_a}v_{N,q}
=\frac{18}{N}\sum_{j\ne a}
(r_a+r_j)p_q'(\theta_a-\theta_j).
}
\tag{14}
\]

The component sum vanishes, so this ambient gradient is already tangent to the trace-zero angle space. Equations (11) and (14) imply

\[
|\partial_{\theta_a}v_{N,q}|
\le
72q(N-1)\frac{(1+q)^2}{(1-q)^4}.
\]

Consequently,

\[
\boxed{
|\nabla v_{N,q}|^2
\le
5184q^2N(N-1)^2
\frac{(1+q)^4}{(1-q)^8}.
}
\tag{15}
\]

This bound is global on the angle torus; it has no collision or antipodal singularity.

## Actual holonomy variance

Set \(q_*=1/32\), \(\kappa=420/121\), and define the numerical constants

\[
B_V=\frac{36}{(1-q_*)^2},
\qquad
G_V=5184\frac{(1+q_*)^4}{(1-q_*)^8}.
\tag{16}
\]

Let \(\mathcal G_N\) be the event that all eigenangles fit in an open semicircle. The free clustering theorem supplies

\[
\mathbb P_{\mu_{N,q}}(\mathcal G_N^c)\le E_N,
\]

\[
E_N=
\binom N3D_*K_{\mathrm f}^{-3}
[(N-2)(N-1)N]^3\rho_{\mathrm f}^{\,N-3},
\qquad N\ge4,
\tag{17}
\]

uniformly for \(q\le q_*\), with

\[
D_*=\left(\frac{32}{31}\right)^{54},
\qquad
\rho_{\mathrm f}=
\frac{e^9\,7^7}{4\,3^{21}}D_*<1,
\]

\[
K_{\mathrm f}=
\left(\frac{\arcsin\sqrt{3/7}}{\pi}\right)^2
\frac{(3/2)^{15}}{2^{18}}e^{-15}.
\tag{18}
\]

Apply the actual-law variance inequality from that theorem to \(v_{N,q}-9(N^2-1)\). Its gradient is unchanged, while (13) gives the useful \(q\)-dependent uniform amplitude. Equations (13)–(17) yield

\[
\operatorname{Var}_{\mu_{N,q}}(v_{N,q})
\le
\frac{G_V}{\kappa}q^2(N-1)^2
+4B_V^2q^2(N^2-1)^2E_N,
\qquad N\ge4.
\tag{19}
\]

For a fully explicit rank-independent constant, put \(b_{\mathrm f}=-\log\rho_{\mathrm f}>0\) and

\[
T_*=
\frac{D_*K_{\mathrm f}^{-3}}{6\rho_{\mathrm f}^{\,3}}
\left(\frac{14}{e b_{\mathrm f}}\right)^{14}.
\tag{20}
\]

Indeed, (17) gives

\[
N^2E_N
\le
\frac{D_*K_{\mathrm f}^{-3}}{6\rho_{\mathrm f}^{\,3}}
N^{14}e^{-b_{\mathrm f}N}
\le T_*.
\]

For \(N=2,3\), the pointwise bound (13) directly gives
\(\operatorname{Var}(v_{N,q})\le9B_V^2q^2N^2\).
Thus one admissible constant in (2) is

\[
\boxed{
C_V=
\max\left\{
9B_V^2,\;
\frac{G_V}{\kappa}+4B_V^2T_*
\right\}.
}
\tag{21}
\]

No bounded-density approximation to the physical holonomy measure is used.

## Physical variance decomposition

The quartic \(V\) is a polynomial in simultaneous position coordinates. The same positive twisted position Gaussian therefore represents both its first and its equal-time second moment. Haar projection gives the exact identity

\[
\boxed{
\operatorname{Var}_{\rho_q}(V)
=
\mathbb E_{\mu_{N,q}}
\left[\operatorname{Var}_{U}(V)\right]
+
\operatorname{Var}_{\mu_{N,q}}(v_{N,q}).
}
\tag{22}
\]

Here \(\operatorname{Var}_{U}(V)\) is the ordinary variance in the fixed-holonomy position Gaussian, and \(\rho_q\) is the actual positive free physical density. Equation (2) controls the second term. The separate [connected vertex bound](free-physical-connected-vertex-bound.md) proves the pointwise estimate \(\operatorname{Var}_{U}(V)\le A_VN^2\), uniformly for \(q\le1/4\). Therefore

\[
\boxed{
\operatorname{Var}_{\rho_q}(V)
\le(A_V+C_Vq^2)N^2,
\qquad 0\le q\le1/32.
}
\tag{22a}
\]

The conditional connected Gaussian variance is retained in this argument; it is not replaced by the square of the mean.

## Smooth second derivative

The Poisson kernel has

\[
p_q''(u)=
-\frac{2q(1-q^2)\cos u}{D_q(u)^2}
+\frac{8q^2(1-q^2)\sin^2u}{D_q(u)^3},
\qquad
D_q(u)=1-2q\cos u+q^2.
\]

Define

\[
\begin{aligned}
P_*&=\frac{1+q_*}{1-q_*},\\
A_1&=\frac{2(1+q_*)}{(1-q_*)^3},\\
A_2&=A_1+\frac{8q_*(1+q_*)}{(1-q_*)^5}.
\end{aligned}
\tag{23}
\]

Then \(\|p_q'\|_\infty\le A_1q\) and \(\|p_q''\|_\infty\le A_2q\) for \(q\le q_*\).

Regard \(r=(r_1,\ldots,r_N)\) as a vector function of the angles. Its Jacobian has row and column absolute sums at most \(2(N-1)\|p_q'\|_\infty\), and therefore

\[
\|Dr\|_{\mathrm{op}}\le2(N-1)\|p_q'\|_\infty.
\]

Furthermore,

\[
\sum_i r_i\nabla^2r_i
=\sum_{i<j}(r_i+r_j)p_q''(\theta_i-\theta_j)
(e_i-e_j)(e_i-e_j)^{\mathsf T}.
\]

Using \(r_i\le NP_*\) and the root sum \(N\,1\) on the trace-zero space bounds this matrix's norm by \(2N^2P_*\|p_q''\|_\infty\). Differentiating (1) twice gives

\[
\nabla^2v_{N,q}
=\frac{18}{N}\left[(Dr)^{\mathsf T}Dr+
\sum_i r_i\nabla^2r_i\right].
\]

Consequently,

\[
\boxed{
\|\nabla^2v_{N,q}\|_{\mathrm{op}}
\le C_HqN,
\qquad
C_H=72q_*A_1^2+36P_*A_2.
}
\tag{24}
\]

This is again global on the angle torus.

## Collision-canceled group Laplacian

For a symmetric common-shift-invariant function, use the group normalization

\[
\Delta_Gv=
\sum_i\partial_i^2v+
\sum_{i<j}
\cot\frac{\theta_i-\theta_j}{2}
(\partial_i-\partial_j)v.
\tag{25}
\]

Fix a pair and choose periodic lifts \(\theta_i=s+t,\theta_j=s-t\), with \(|t|\le\pi/2\). Let \(\varphi(u)\) be \(v_{N,q}\) with this pair replaced by \(s+u,s-u\). Permutation symmetry makes \(\varphi\) even, so \(\varphi'(0)=0\); equation (24) gives \(|\varphi''|\le2C_HqN\). Since \(|t\cot t|\le1\),

\[
\left|
\cot\frac{\theta_i-\theta_j}{2}
(\partial_i-\partial_j)v_{N,q}
\right|
\le2C_HqN.
\]

There is no collision singularity after this cancellation. The flat trace is bounded by \((N-1)C_HqN\), because the Hessian annihilates the common-shift direction. Summing the root terms therefore yields

\[
|\Delta_Gv_{N,q}|\le C_HqN(N^2-1).
\tag{26}
\]

Let

\[
\chi_{\mathrm B}(U)=\det(1-q\operatorname{Ad}U)^{-9},
\qquad b=\log\chi_{\mathrm B}.
\]

Its angular gradient obeys

\[
\partial_i b
=-18q\sum_{j\ne i}
\frac{\sin(\theta_i-\theta_j)}{D_q(\theta_i-\theta_j)},
\qquad
|\partial_i b|\le B_bq(N-1),
\qquad
B_b=\frac{18}{(1-q_*)^2}.
\]

Put

\[
D_V=\frac{72(1+q_*)^2}{(1-q_*)^4}.
\]

The component estimate preceding (15) gives \(|\partial_i v_{N,q}|\le D_Vq(N-1)\). Hence

\[
\boxed{
\left|\Delta_Gv_{N,q}+2\nabla b\cdot\nabla v_{N,q}\right|
\le C_LqN(N^2-1),
\qquad
C_L=C_H+2q_*B_bD_V.
}
\tag{27}
\]

## Physical Casimir covariance

Write \(C_{\mathrm B}\) and \(C_{\mathrm F}\) for the bosonic and fermionic gauge Casimirs, and set

\[
c_{\mathrm B}=-\frac{\Delta_G\chi_{\mathrm B}}{\chi_{\mathrm B}}.
\]

The quartic \(V\) is gauge invariant. Consequently, Casimir insertion in its twisted boson trace is

\[
\operatorname{Tr}_{\mathrm B}
\left(U_{\mathrm B}C_{\mathrm B}Vq^Q\right)
=-\Delta_G\left(\chi_{\mathrm B}v_{N,q}\right).
\]

Gauss' law identifies \(C_{\mathrm F}\) with \(C_{\mathrm B}\) on the physical space, which \(V\) preserves. Dividing by \(\chi_{\mathrm B}\), multiplying by the fermion character, and integrating over the group therefore gives the exact identity

\[
\boxed{
\operatorname{Cov}_{\rho_q}(C_{\mathrm F},V)
=
\operatorname{Cov}_{\mu_{N,q}}(c_{\mathrm B},v_{N,q})
-
\mathbb E_{\mu_{N,q}}
\left[\Delta_Gv_{N,q}+2\nabla b\cdot\nabla v_{N,q}\right].
}
\tag{28}
\]

No physical mixed expectation is factorized in this step. At fixed rank and \(q<1\), polynomial coordinate and charge insertions are trace integrable against the oscillator thermal factor, so group differentiation is justified by occupation cutoffs; the identity at \(q=0\) holds directly.

The [free gauge Casimir variance](free-gauge-casimir-variance.md#actual-law-fluctuation) establishes

\[
\operatorname{Var}_{\mu_{N,q}}(c_{\mathrm B})
\le C_Bq^2N^4
\]

with rank-independent \(C_B\). Together with (2), Cauchy–Schwarz gives

\[
|\operatorname{Cov}_{\mu_{N,q}}(c_{\mathrm B},v_{N,q})|
\le\sqrt{C_BC_V}\,q^2N^3.
\tag{29}
\]

Combining (27)–(29) proves

\[
\boxed{
\left|\operatorname{Cov}_{\rho_q}(C_{\mathrm F},V)\right|
\le
\left(C_L+q_*\sqrt{C_BC_V}\right)qN^3,
\qquad N\ge2,\quad 0\le q\le1/32.
}
\tag{30}
\]

This covariance bound concerns the actual free physical density. It supplies no nonzero-coupling remainder estimate.
