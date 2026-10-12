# Radial energy from negative weight

## Result

Let $\Omega_N$ be the normalized actual physical zero state used in [Selected ground energy equivalence](selected-ground-equivalence.md), and set

$$
d=N^2-1,\qquad D=9d,\qquad
\kappa_N=4\sqrt{2Nd},\qquad
a_D=\frac{(D-1)(D-3)}8,\qquad
b_N=\left(\frac{\kappa_N}{2a_D}\right)^{1/3}.
\tag{1}
$$

For every $N\ge3$, the negative-weight equation and radial virial identity prove

$$
\boxed{\begin{aligned}
\langle r^{-q}\rangle_{\Omega_N}&\le b_N^q
&& (0<q\le3),\\
\left\langle\frac V{r^2}\right\rangle_{\Omega_N}
&\le\frac{\kappa_Nb_N}{2},\\
\mathfrak D_N
:=2\left\|\left(\partial_r+\frac{D-1}{2r}\right)\Omega_N\right\|^2
&\le\frac{b_N^2}{2}+3\sqrt{\kappa_Nb_N}.
\end{aligned}}
\tag{2}
$$

In particular,

$$
\begin{aligned}
b_N^2&=\left(\frac8{3^{8/3}}+o(1)\right)N^{-5/3},\\
\mathfrak D_N&\le\left(4\,3^{1/3}+o(1)\right)N^{1/3}.
\end{aligned}
\tag{3}
$$

This is a global bound with no lower annular mass or upper positive-radius moment assumption. The first line improves the constant in the preceding inverse-square bound. Together with the selected ground energy equivalence, it gives $\mathfrak E_N=O(N^{1/3})$ for the actual global selected family. It does not prove the required $O(N^{-1})$ estimate or produce a positive eigenvalue.

A scalar factorized comparison at the end attains the leading constant in (3), while satisfying the homogeneous scalar equation, the same total Yukawa norm bound, and the same radial response identity and radial multiplier bound. It is not a BFSS state. It shows precisely why those inputs alone cannot improve the power of $N$. This note records a twenty-third-batch derivation.

## Weighted notation and domain

Use the actual canonical Hamiltonian

$$
H=-\frac12\Delta+V+F,\qquad
V\ge0,\qquad \|F(X)\|\le\kappa_Nr,
\tag{4}
$$

with $V$ homogeneous of degree four and $F$ homogeneous of degree one. These are the conventions of [the radial spinor calculation](radial-spinor-energy.md#coefficient-convention). In this note $F_p$ always means the expectation of the **total** Yukawa multiplier with weight $r^{-p}$; it is not the radial fermion block called $F_2$ in the selected-channel calculation.

Put $\Phi(r,n)=r^{(D-1)/2}\Omega_N(rn)$. All half-density norms use $dr\,d\sigma(n)$ and the fermion inner product. Write

$$
\begin{gathered}
M_q=\langle r^{-q}\rangle_{\Omega_N},\qquad
V_p=\langle r^{-p}V\rangle_{\Omega_N},\qquad
F_p=\langle r^{-p}F\rangle_{\Omega_N},\\
P_p=\int r^{-p}\|\partial_r\Phi\|^2,\qquad
K_p=\int r^{-p-2}
\left(\frac12\|\nabla_{S^{D-1}}\Phi\|^2+a_D\|\Phi\|^2\right),\\
L_p=\int r^{-p-2}\|\nabla_{S^{D-1}}\Phi\|^2,\qquad
J_p=\int r^{-p}\left\|\partial_r\Phi-\frac{p+1}{2r}\Phi\right\|^2.
\end{gathered}
\tag{5}
$$

The integrals in (5) include the sphere and the fermion norm. In particular $K_p=L_p/2+a_DM_{p+2}$. The radial square can equivalently be written in the original Euclidean measure as

$$
J_p=\int_{\mathbb R^D}r^{-p}
\left\|\partial_r\Omega_N+\frac{D-p-2}{2r}\Omega_N\right\|^2dX
=P_p-\frac{(p+1)^2}{4}M_{p+2}\ge0.
\tag{6}
$$

Only $p=1,2$ is needed. Their global domains can be established before any quantitative moment estimate. Local elliptic regularity of $H\Omega_N=0$ makes $\Omega_N$ smooth and bounded on compact sets. Since $D\ge72$, normalization therefore implies $M_q<\infty$ for every $0<q\le4$: near zero integrate a bounded density against $r^{D-1-q}$, and outside the unit ball the weight is bounded.

Take radial cutoffs $\chi_{\delta,R}$ equal to one on $[2\delta,R]$, zero outside $[\delta,2R]$, with derivatives of order $j$ bounded by $C_jr^{-j}$ on their two transition collars. The compact scalar IMS identity gives

$$
\frac12\|\nabla(f\Omega_N)\|^2+
\langle f^2V\rangle
=-\langle f^2F\rangle+\frac12\||\nabla f|\Omega_N\|^2,
\qquad f=\chi_{\delta,R}r^{-p/2}.
\tag{7}
$$

For $p=1$, the Yukawa term is bounded by $\kappa_N$; for $p=2$, it is bounded by $\kappa_NM_1$. The derivative term is bounded by a fixed multiple of $M_{p+2}$. Fatou's lemma gives $\nabla(r^{-p/2}\Omega_N)\in L^2$ and $V_p<\infty$. Subtracting the derivative of the scalar weight gives $r^{-p/2}\nabla\Omega_N\in L^2$, hence all the nonnegative quantities in (5) are finite. Also $\langle r^{-p}|F|\rangle<\infty$.

These facts justify both weighted identities below. For the equation, use $\chi_{\delta,R}^2r^{-p}\Omega_N$ as a compact test. For the virial, use the symmetrized radial vector field $\chi_{\delta,R}^2r^{1-p}\partial_r$ in the half-density representation. Every cutoff error is bounded by an integral over the transition collars of

$$
r^{-p}\|\nabla\Omega_N\|^2,
\qquad r^{-p}V\|\Omega_N\|^2,
\qquad r^{-p}\|F\|\|\Omega_N\|^2,
\qquad r^{-p-2}\|\Omega_N\|^2,
\tag{8}
$$

in Euclidean measure. Each is integrable by the preceding argument. Their collar integrals vanish as $\delta\downarrow0$ and $R\uparrow\infty$. The same cutoff argument proves (6). Thus neither a global unbounded-generator domain assumption nor a positive-radius moment is needed for these singular virial tests. The radial tests preserve the physical subspace.

## Exact weighted identity

In half-density coordinates,

$$
\widetilde H=-\frac12\partial_r^2+
\frac{-\Delta_{S^{D-1}}/2+a_D}{r^2}+r^4V(n)+rF(n).
\tag{9}
$$

Testing the zero equation with $r^{-p}\Phi$ and taking the real part gives

$$
0=\frac12P_p+K_p+V_p+F_p
-\frac{p(p+1)}4M_{p+2}.
\tag{10}
$$

The radial virial with coefficient $a(r)=r^{1-p}$ gives

$$
0=(1-p)P_p+2K_p-4V_p-F_p
-\frac{p(p+1)(1-p)}4M_{p+2}.
\tag{11}
$$

Eliminating $V_p$ and $F_p$ first yields

$$
\begin{aligned}
V_p&=\left(\frac12-\frac p3\right)P_p+K_p
+\frac{p(p+1)(p-2)}{12}M_{p+2},\\
F_p&=-\left(1-\frac p3\right)P_p-2K_p
-\frac{p(p+1)(p-5)}{12}M_{p+2}.
\end{aligned}
\tag{12}
$$

Substitution of (6) gives the useful positive form

$$
\boxed{\begin{aligned}
2V_p+\frac p3J_p&=-F_p,\\
-F_p&=L_p+\left(1-\frac p3\right)J_p
+\frac{(D-2)^2-p^2}{4}M_{p+2}.
\end{aligned}}
\tag{13}
$$

Although the algebra holds for other weights whenever the terms are finite, the domain argument here establishes (13) only at the two weights being used, $p=1,2$.

At $p=1$, (4) and (13) prove

$$
2a_DM_3+L_1+\frac23J_1=-F_1\le\kappa_N.
\tag{14}
$$

Thus $M_3\le\kappa_N/(2a_D)$. Monotonicity of probability $L^q$ norms gives $M_q\le M_3^{q/3}\le b_N^q$ for $0<q\le3$. At $p=2$, the first identity in (13) gives

$$
V_2+\frac13J_2=-\frac12F_2
\le\frac{\kappa_N}{2}M_1
\le\frac{\kappa_Nb_N}{2}.
\tag{15}
$$

The retained nonnegative radial square in (15) is weighted by $r^{-2}$. It is not the unweighted derivative in $\mathfrak D_N$.

## Optimal mixture at weight two

There is a second derivation of the leading potential constant that uses only weight two and makes the optimal combination of the scalar inequalities explicit. Define

$$
\widehat a_D=\frac{D(D-4)}8=a_D-\frac38>0.
\tag{16}
$$

From (10), $P_2\ge9M_4/4$, $K_2\ge a_DM_4$, and $-F_2\le\kappa_NM_1$, one gets the Hardy-IMS bound

$$
V_2\le\kappa_NM_1-\widehat a_DM_4.
\tag{17}
$$

The virial bound (15), before using $M_1\le b_N$, is $V_2\le\kappa_NM_1/2$. Their convex combination with weight $\lambda$ on the latter gives

$$
V_2\le\left(1-\frac\lambda2\right)\kappa_NM_1
-(1-\lambda)\widehat a_DM_4,
\qquad 0\le\lambda\le1.
\tag{18}
$$

For $0\le\lambda<1$, take the pointwise supremum of the right-hand multiplier over $r>0$. Its cube is

$$
\frac{27\kappa_N^4}{256\widehat a_D}
\frac{(1-\lambda/2)^4}{1-\lambda}.
\tag{19}
$$

The minimum occurs at $\lambda=2/3$. Equivalently, maximize $(2\kappa_N/3)r^{-1}-(\widehat a_D/3)r^{-4}$, whose maximizing radius obeys $r^3=2\widehat a_D/\kappa_N$. The resulting bound is

$$
\boxed{
V_2\le\left(\frac{\kappa_N^4}{16\widehat a_D}\right)^{1/3}
=\left(\frac{512N^2d}{9(9d-4)}\right)^{1/3}.
}
\tag{20}
$$

This is the exact optimum within the one-parameter mixture (18) followed by pointwise optimization. It is not a claim of a globally optimal BFSS bound. The weight-one argument improves (20) slightly at finite $N$, replacing $\widehat a_D$ by $a_D$:

$$
V_2\le\frac{\kappa_Nb_N}{2}
=\left(\frac{\kappa_N^4}{16a_D}\right)^{1/3}.
\tag{21}
$$

Both have leading coefficient $8/3^{4/3}$ multiplying $N^{2/3}$.

## Actual radial response

For the specific symmetrized radial Yukawa multiplier of [the radial spinor identity](radial-spinor-energy.md#coefficient-convention), the actual compact-cutoff calculation gives

$$
\begin{gathered}
s_\chi^2:=2\|\chi\Phi'+\tfrac12\chi'\Phi\|^2
=\frac12\|(\chi'-\chi/r)\Phi\|^2
-\frac38\langle\chi^2F_{\rm rad}\rangle,\\
\|F_{\rm rad}(X)\|\le\frac{8\sqrt2}{r}\sqrt{V(X)}.
\end{gathered}
\tag{22}
$$

The second line and $V_2<\infty$ imply $\langle|F_{\rm rad}|\rangle\le8\sqrt2\sqrt{V_2}<\infty$. For the cutoffs used above, $\|\chi'\Phi\|\to0$, while $\chi\Phi/r\to\Phi/r$. Equation (22) and Fatou first prove $\Phi'\in L^2$; dominated convergence then gives the exact global identity

$$
\boxed{
\mathfrak D_N=2\|\Phi'\|^2
=\frac12M_2-\frac38\langle F_{\rm rad}\rangle.
}
\tag{23}
$$

Consequently

$$
\mathfrak D_N
\le\frac12M_2+3\sqrt2\sqrt{V_2}
\le\frac12b_N^2+3\sqrt{\kappa_Nb_N},
\tag{24}
$$

as claimed. The fixed-rank global domain conclusion is obtained directly here; the proof does not insert an assumed uniform upper bound for $\langle r\rangle$ or $\langle r^2\rangle$.

## Probability and profile

Let $f(r)=\|\Phi(r,\cdot)\|$ in the angular fermion Hilbert space and write $\Phi=f u$ on $\{f>0\}$, with $\|u(r)\|=1$. The real part of $\langle u,u'\rangle$ vanishes, so

$$
\mathfrak D_N
=2\int|f'|^2\,dr+2\int f^2\|u'\|^2\,dr
=\frac12\int\frac{|\rho'|^2}{\rho}\,dr
+2\int\rho\|u'\|^2\,dr,
\qquad \rho=f^2.
\tag{25}
$$

The standard almost-everywhere interpretation applies at zeros of $f$. Thus the probability Fisher term is only one part of the energy; the second term measures radial change of the full angular and fermionic profile. Inverse moments control neither term from above at the desired scale. A broad radial probability distribution alone also does not bound the profile term. Formula (24) controls their sum through the actual radial Ward identity, but only at the scale in (3).

## Limitation of the scalar input

The power in (3) is attained by an explicit comparison problem satisfying all scalar inputs used above. Keep the same $D$ and $\kappa_N$, set

$$
g=\frac{2\kappa_N}{D+1},\qquad
W(r)=\frac g3r^3,\qquad
\Omega^{\rm c}(X)=C e^{-W(r)},
\tag{26}
$$

and consider the scalar Friedrichs operator

$$
H^{\rm c}=\frac12(\nabla+\nabla W)^*(\nabla+\nabla W)
=-\frac12\Delta+V^{\rm c}+F^{\rm c},
\qquad
V^{\rm c}=\frac{g^2r^4}{2},\qquad F^{\rm c}=-\kappa_Nr.
\tag{27}
$$

Here $\Delta W=g(D+1)r$, so $H^{\rm c}\Omega^{\rm c}=0$. Its exact inverse moments, for $q<D$, are

$$
M_q^{\rm c}
=\left(\frac{2g}{3}\right)^{q/3}
\frac{\Gamma((D-q)/3)}{\Gamma(D/3)}.
\tag{28}
$$

The gamma recurrence gives

$$
\langle r\rangle_{\rm c}=\frac{D-2}{2g}M_2^{\rm c},
\qquad
\langle r^4\rangle_{\rm c}=\frac{D+1}{2g}\langle r\rangle_{\rm c},
\qquad
\mathfrak D_N^{\rm c}=\frac{3D-5}{2}M_2^{\rm c}.
\tag{29}
$$

Assign the auxiliary comparison multiplier $F_{\rm rad}^{\rm c}=-8gr$. It obeys

$$
|F_{\rm rad}^{\rm c}|=\frac{8\sqrt2}{r}\sqrt{V^{\rm c}},
\qquad
\mathfrak D_N^{\rm c}=\frac12M_2^{\rm c}
-\frac38\langle F_{\rm rad}^{\rm c}\rangle_{\rm c}.
\tag{30}
$$

In fact its full compact-cutoff identity (22) also holds: the half-density logarithmic derivative is $u_0=(D-1)/(2r)-gr^2$, and $-u_0'-u_0/r=3gr$ proves the identity by one integration by parts. The radial profile is constant in this scalar example, so all its radial energy is the probability term in (25).

At the BFSS values of $D$ and $\kappa_N$, the elementary large-argument gamma ratio in (28) gives

$$
\mathfrak D_N^{\rm c}
=\left(4\,3^{1/3}+o(1)\right)N^{1/3},
\qquad
M_q^{\rm c}\asymp N^{-5q/6}\quad(q\text{ fixed}).
\tag{31}
$$

This comparison has neither the BFSS matrix potential nor the sixteen-charge algebra. Its auxiliary radial multiplier is not being identified with the BFSS fermion construction. Therefore it supplies no lower bound or counterexample for the actual $\mathfrak D_N$. It establishes a precise limit of the scalar argument: homogeneity, the negative-weight virial identities, Hardy positivity, the total Yukawa norm bound, and the radial response identity with its stated multiplier bound remain compatible with $N^{1/3}$ radial energy. A better actual BFSS estimate must use additional matrix or fermionic correlation information.

The subsequent [radial profile optimization](radial-profile-optimization.md) strengthens this limitation: the same leading constant holds even after optimizing over every compact radial multiplier. It also gives the exact actual profile form with the angular spinor derivative and cutoff cost retained.
