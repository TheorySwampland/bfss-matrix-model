# Seed spectral moment

Date: 2026-10-20. Batch: 067. Status: exact third and fourth spectral moments of the physical Gaussian seed, extracted from the retained full-image matrices, and finite point-atom upper bounds. These upper bounds do not prove that an atom exists.

The unit [ENTRY](../ENTRY.md) was read fully. The sole numerical input is the existing exact [twelve-vector matrix record](yukawa-leakage-trial-4-3.json) from [Yukawa angular trial](yukawa-angular-trial.md). The separate [physical Gaussian moment certificate](physical-gaussian-moment-certificate.md) supplies the determinacy and full-frame certificate theorem; the calculation here supplies only one evaluated source. No Wick contraction, optimization, or old search was rerun.

## Exact retained image

Let \(f=f_\omega\) be the normalized actual SU(3) seed, and use the twelve dilated basis vectors from the preceding note, in its channel-major order. Write \(G,H_1,H_2\) for their exact Gram matrix, full first Hamiltonian matrix, and full second Hamiltonian matrix:

$$
(H_1)_{ij}=\langle v_i,Hv_j\rangle,\qquad
(H_2)_{ij}=\langle Hv_i,Hv_j\rangle.
\tag{1}
$$

The first basis vector is \(v_0=f\). At every width the complete vector \(Hf\) belongs to this span. Its coefficient vector is

$$
\begin{aligned}
x=\bigg(&18\omega+216\omega^{-2},\
\tfrac{\omega}{2}-12\omega^{-2},\
\tfrac{12}{37}\omega^{-2},\
\omega^{-1/2},0,0,\
\omega^{-2},0,0,0,0,0\bigg).
\end{aligned}
\tag{2}
$$

Indeed, the scalar radial Laguerre basis has
\(L_1^{35}(r^2)=36-r^2\) and
\(r^4=1332-74L_1^{35}(r^2)+2L_2^{35}(r^2)\).
The separate degree-four angular basis vector is
\((V-6r^4/37)s\).
Together these identities represent the actual \(T f+V f+B f\), including the Yukawa term.

The new rational calculation also verifies this directly from the full-image matrix:

$$
x=G^{-1}H_1e_0,\qquad
(H_2)_{00}-x^*Gx=0.
\tag{3}
$$

The second equality is the exact squared norm of the discarded seed image. Its vanishing is what licenses the following higher spectral moments; compressed matrix powers alone would not.

Let \(m_j=\langle f,H^jf\rangle\). Since \(f\) is a physical polynomial Gaussian, all these moments exist. From \(Hf=\sum_i x_iv_i\),

$$
\boxed{
m_0=1,\quad m_1=(H_1)_{00},\quad m_2=(H_2)_{00},
\quad m_3=x^*H_1x,\quad m_4=x^*H_2x.}
\tag{4}
$$

At the retained rational width \(\omega=8649/2401\), their approximate displays are

$$
(m_0,m_1,m_2,m_3,m_4)
\simeq
(1,\ 81.4863446410,\ 6750.5086102448,\
568398.8865365803,\ 48633876.820375144).
\tag{5}
$$

The [new result record](seed-spectral-moment.json) retains the exact rational numbers, the image vector, and the zero leakage identity. The [extraction program](seed_spectral_moment.py) reads the previously stored matrices and performs rational linear algebra only.

## Finite atom upper bound

Let \(\mu_f\) be the spectral measure of \(H\) in \(f\). The actual physical Hamiltonian satisfies \(H\ge0\), so this is a probability measure on \([0,\infty)\). Define

$$
M_0=(m_{i+j})_{i,j=0}^2,\qquad
M_1=(m_{i+j+1})_{i,j=0}^1,\qquad
z_k(E)=(1,E,\ldots,E^k)^t.
\tag{6}
$$

Both displayed matrices are positive definite for these exact data. The Christoffel kernels are

$$
K_0(E)=z_2(E)^*M_0^{-1}z_2(E),\qquad
K_1(E)=z_1(E)^*M_1^{-1}z_1(E).
\tag{7}
$$

For any polynomial \(p\) of degree at most two with \(p(E)=1\),
\(\mu_f(\{E\})\le\int|p|^2\,d\mu_f\).
Minimizing this positive quadratic form gives \(1/K_0(E)\). For degree at most one, positivity of \(H\) likewise gives
\(E\mu_f(\{E\})\le\int x|p(x)|^2\,d\mu_f(x)\).
Thus, for \(E>0\),

$$
\boxed{
\|P_Ef\|^2=\mu_f(\{E\})
\le
\min\left\{\frac1{K_0(E)},\frac1{EK_1(E)}\right\}.}
\tag{8}
$$

One can also push \(\mu_f\) to the symmetric square-root measure, assigning half the mass to each of \(\sqrt x\) and \(-\sqrt x\). Its even and odd polynomial blocks through degree four have Gram matrices \(M_0\) and \(M_1\). Its Christoffel kernel at \(\sqrt E\) is \(K_0(E)+EK_1(E)\), so

$$
\mu_f(\{E\})\le\frac2{K_0(E)+EK_1(E)}.
\tag{9}
$$

This symmetric bound is compatible with (8); at these finite degrees it need not improve the smaller of the two separate bounds.

At the exact rational center of the retained trial,
\(E\simeq86.6744690359\), the new values are

| Bound | Value |
| --- | ---: |
| \(1/K_0(E)\) | \(0.6141420214568561\) |
| \(1/(EK_1(E))\) | \(0.8316324863532369\) |
| \(2/(K_0(E)+EK_1(E))\) | \(0.7065285125988064\) |

The strongest displayed statement is therefore

$$
\boxed{\|P_Ef_\omega\|^2\le0.614143.}
\tag{10}
$$

The rounded upper number in (10) is above the exact rational result. This is a bound on the seed's mass at a specified point. It is not an interval atom count, a full point-space rank bound, or a bound on the different optimized twelve-vector trial. In particular, one Gaussian has no established capture bound for every possible parent. It provides an evaluated physical moment input for the separate full-frame theorem without assuming the unknown parent projection.
