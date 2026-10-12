# SU(2) projected Gaussian integral

Date: 2026-10-12. Status: exact finite-dimensional variational formula, pending independent review. This route avoids choosing eigenvalue coordinates near a weight tie. Its sharp uniform $O(k^{1/3})$ upper remainder remains open. The separate [uniform Gaussian upper bound](su2-uniform-gaussian-upper.md) proves $O(k^{1/3}(1+\log k))$ across all ties and third-row boundary transitions by taking the square root of the gauge-averaged density; it does not require the linear amplitude projection developed here. The [strict-cone trial estimate](su2-anisotropic-trial-remainder.md) supplies the sharper remainder on its stated strata.

## Trial

Let $X\in\mathbb R^{9\times3}$, $Q=X^tX$, and pair its first six rows into the complex matrix $Z\in\mathbb C^{3\times3}$. For dominant common-parity integers $m_1\ge m_2\ge m_3\ge0$, use the existing harmonic gauge-invariant highest polynomial

$$
P_m(Z)=\Delta_1^{(m_1-m_2)/2}\Delta_2^{(m_2-m_3)/2}(\det Z)^{m_3},
$$

where $\Delta_j$ is the leading principal $j\times j$ minor of $ZZ^t$. For a real positive definite $3\times3$ matrix $\Omega$, put

$$
\Omega_R=R\Omega R^t,\qquad
A_\Omega(X)=\int_{SO(3)}e^{-\operatorname{tr}(\Omega_RQ)/2}\,dR,
\qquad
f_{m,\Omega}=P_mA_\Omega.
\tag{1}
$$

Haar measure is normalized. The amplitude is strictly positive, smooth, invariant under both spatial rotation and color rotation, and rapidly decreasing. Therefore (1) is a nonzero physical gauge singlet of the exact ordinary Spin(9) type $(m_1,m_2,m_3,0)$. Multiplication by any fixed gauge-singlet fermionic highest vector gives the corresponding bounded type shift and zero Yukawa expectation.

An individual Gaussian inside the average is spatially invariant but fails color invariance unless $\Omega$ is scalar. Averaging the amplitude in (1) is essential; averaging its probability density would not project the state into the singlet sector.

## Gaussian norm

Define

$$
I_m(A)=\int_{\mathbb R^{27}}|P_m(X)|^2e^{-\operatorname{tr}(AQ)}\,dX,
\qquad A>0,
$$

and let

$$
\lambda=\left(\frac{m_1-m_3}{2},\frac{m_2-m_3}{2},0\right),
\qquad \nu=m_3+\frac92.
$$

For a positive definite matrix $G$, define the normalized real spherical polynomial by the explicit compact integral

$$
\Phi_\lambda(G)
=\int_{SO(3)}
\det((RGR^t)_{[1]})^{\lambda_1-\lambda_2}
\det((RGR^t)_{[2]})^{\lambda_2}\,dR.
\tag{2}
$$

In particular $\Phi_\lambda(I)=1$. It equals the real zonal polynomial, or Jack polynomial of parameter $2$, divided by its value at $I$. Then

$$
\boxed{\frac{I_m(A)}{I_m(I)}
=(\det A)^{-\nu}\Phi_\lambda(A^{-2}).}
\tag{3}
$$

Here the argument is $A^{-2}$, not $A^{-1}$.

To see (3), substitute $X=UA^{-1/2}$, obtaining the Jacobian $(\det A)^{-9/2}$. On the holomorphic polynomial space, use the standard complex Gaussian Fischer inner product. If $\rho(g)P(Z)=P(Zg)$, then $\rho(g)^*=\rho(g^*)$. Thus the remaining normalized norm is

$$
\frac{\|\rho(A^{-1/2})P_m\|_F^2}{\|P_m\|_F^2}
=\frac{\langle P_m,\rho(A^{-1})P_m\rangle_F}{\|P_m\|_F^2}.
\tag{4}
$$

The polynomial is a highest vector for the left $GL(3)$ action, with partition $m$. The commuting right action on this highest-vector space is the irreducible polynomial representation of the same partition. Removing the determinant character leaves highest weight $2\lambda$ and a one-dimensional orthogonal-invariant line. Its normalized spherical matrix coefficient at $g$ is $\Phi_\lambda(g^tg)$. This is the standard $GL(3,\mathbb R)/O(3)$ identity; the determinant twist contributes $(\det A)^{-m_3}$. A reference for the spherical coefficient and the principal-minor integral is [Macdonald, *Symmetric Functions and Hall Polynomials*, Chapter VII, (3.24) and (4.10)](https://math.berkeley.edu/~corteel/MATH249/macdonald.pdf). Applying this identity to (4) proves (3).

As elementary checks, with $x_i=a_i^{-2}$ for $A=\operatorname{diag}(a_i)$,

$$
\Phi_{(1,0,0)}=\frac{x_1+x_2+x_3}{3},\qquad
\Phi_{(1,1,0)}=\frac{x_1x_2+x_1x_3+x_2x_3}{3},
$$

$$
\Phi_{(2,0,0)}
=\frac{3\sum_i x_i^2+2\sum_{i<j}x_ix_j}{15},
\qquad
\Phi_{(2,1,0)}
=\frac{2\sum_{i\ne j}x_i^2x_j+3x_1x_2x_3}{15}.
\tag{5}
$$

These formulas were also checked directly by expanding $P_m$ into complex monomials and summing the squared coefficient times the product of exponent factorials, for $m=(2,0,0),(2,2,0),(4,0,0),(4,2,0),(3,1,1)$. This is a consistency check, not a replacement for the representation argument.

## Energy formula

All derivatives below are Fréchet derivatives on the space of real symmetric matrices. Set

$$
B_R=\frac{\Omega+\Omega_R}{2},\qquad
K_R=\frac{\Omega\Omega_R+\Omega_R\Omega}{2},\qquad
N_m(\Omega)=\int_{SO(3)}I_m(B_R)\,dR.
\tag{6}
$$

Then $\|f_{m,\Omega}\|^2=N_m(\Omega)$. Indeed the norm initially contains two color integrals, and conjugation invariance of $I_m$ removes one of them.

For $a<b$, write $E_{aa}$ for a diagonal matrix unit and $S_{ab}=(E_{ab}+E_{ba})/2$. Define

$$
\mathcal V I(A)=\sum_{a<b}
\left(D^2I(A)[E_{aa},E_{bb}]
-D^2I(A)[S_{ab},S_{ab}]\right).
\tag{7}
$$

The exact kinetic and quartic expectations in the normalized trial are

$$
\boxed{
\langle T\rangle
=-\frac1{2N_m(\Omega)}
\int_{SO(3)}DI_m(B_R)[K_R],dR,
\qquad
\langle V_4\rangle
=\frac1{N_m(\Omega)}
\int_{SO(3)}\mathcal V I_m(B_R)\,dR.
}
\tag{8}
$$

For the kinetic formula, polarization of the harmonic integration-by-parts identity gives, for real amplitudes $A,B$,

$$
\operatorname{Re}\int\nabla(P_mA)^*\cdot\nabla(P_mB)
=\int|P_m|^2\nabla A\cdot\nabla B.
$$

For two Gaussian factors, the right side is the integral of $\operatorname{tr}(K_RQ)|P_m|^2e^{-\operatorname{tr}(B_RQ)}$. The identity $DI_m(A)[K]=-\int\operatorname{tr}(KQ)|P_m|^2e^{-\operatorname{tr}(AQ)}$ yields the first formula in (8), including the factor $1/2$ in $T$. For the potential, $\operatorname{tr}(S_{ab}Q)=Q_{ab}$, so (7) integrates exactly $\sum_{a<b}(Q_{aa}Q_{bb}-Q_{ab}^2)$.

Consequently (2), (3), and (6)–(8) constitute an exact variational energy formula involving two compact three-dimensional color integrals and differentiation of positive definite $3\times3$ matrices. There is no singularity when two eigenvalues of $\Omega$ agree. A third label $m_3=0$ is also permitted. For scalar $\Omega=\omega I$ and rectangular $m$, the formula reduces to the existing [determinant Gaussian calculation](rectangular-threshold-remainder.md).

## Remaining estimate

For positive $m_i$, a natural frequency choice is $\omega_i=m_i/q_i^*(m)$, where $q^*$ is the classical optimizer. At $m_3=0$, use the continuous boundary value $\omega_3=\sqrt{2(q_1^*+q_2^*)}$. On $ak\le m_2\le m_1\le Mk$, these frequencies are of order $k^{1/3}$, uniformly down to the boundary and across weight ties.

To finish the desired upper theorem with this family, one still has to bound the ratio in (8) by $F(m)+Ck^{1/3}$ uniformly for this choice, or for a bounded correction of it. Equation (3) does not supply that bound on its own. In particular, a Rayleigh quotient for the unaveraged color Gaussian does not automatically bound the quotient after projection.

Near a positive tie, balancing a pair of labels with gap $\delta$ changes the classical energy by $O(k^{-2/3}\delta^2)$ on the indicated compact cone. Thus gaps at most $\sqrt{k}$ can potentially be handled with a common frequency at the allowed error scale. This observation suggests a cluster analysis of (8), but the accompanying uniform quantum estimate has not been proved here. A small third label requires retaining its linear classical cost and is not covered by the same balancing argument.
