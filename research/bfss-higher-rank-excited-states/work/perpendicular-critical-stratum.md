# Perpendicular critical stratum

Date: 2026-10-14. Batch: 041. The unit [ENTRY](../ENTRY.md) was reread fully. This is a new algebraic classification, not an independent review. The accepted perpendicular quartic in [mixed polarization](nonlinear-mixed-polarization.md#full-perpendicular-configuration-quartic) is the input. Its accepted coefficient satisfies $\kappa>4/7$; no numerical coefficient certificate is rerun here.

## Result

Let $W=\operatorname{Sym}_0(3,\mathbb R)$ have the trace inner product, let $b=(b_4,\ldots,b_9)\in W^6$, and put

$$
B=\sum_a\operatorname{Tr}b_a^2,\qquad
C=\left(\sum_a b_a^2\right)_0,\qquad
V(b)=\eta\operatorname{Tr}C^2-\frac{B^2}{21}
+\frac27\sum_{a<c}\|[b_a,b_c]\|_F^2,
\qquad \eta=\frac32\kappa-\frac47.
\tag{1}
$$

Every nonzero critical point of $V$ has $V=0$. For the accepted range $\kappa>4/7$, all such points are classified as follows. Define the trace-orthonormal off-diagonal matrices

$$
E_{ij}=\frac{e_{ij}+e_{ji}}{\sqrt2},\qquad
O=\operatorname{span}(E_{23},E_{31},E_{12})\subset W.
$$

Up to color conjugation by $\operatorname{SO}(3)$ and spatial rotation by $\operatorname{SO}(6)$, the complete nonzero critical set is

$$
\boxed{\quad
b_4=\sqrt t\,E_{23},\qquad
b_5=\sqrt t\,E_{31},\qquad
b_6=\sqrt t\,E_{12},\qquad
b_7=b_8=b_9=0,\qquad t>0.
\quad}
\tag{2}
$$

In particular, nonzero critical zeros exist. Their color Gram matrix has rank three, their spatial rank is three, and $C=0$. No nonzero-$C$ critical stratum survives in the accepted coefficient range. The nonzero critical cone is a smooth 16-dimensional manifold; its unit-sphere link has dimension 15.

## Gram stationarity

Choose any trace-orthonormal basis of $W$ and form the positive semidefinite Gram operator

$$
M=\sum_a b_a\otimes b_a\in\operatorname{Sym}(W),\qquad
\operatorname{Tr}_W M=B.
$$

Every positive semidefinite operator on $W$ is realized by six profiles, since $\dim W=5$. Let $T(M)=C$, and define its adjoint

$$
J_Z=T^*(Z),\qquad
J_Z X=\frac12(ZX+XZ)-\frac13\operatorname{Tr}(ZX)I_3.
\tag{3}
$$

Polarizing the traceless $3\times3$ identity $\operatorname{Tr}A^4=(\operatorname{Tr}A^2)^2/2$ gives

$$
2\operatorname{Tr}(A^2D^2)+\operatorname{Tr}(ADAD)
=\frac12\operatorname{Tr}A^2\operatorname{Tr}D^2
+(\operatorname{Tr}AD)^2.
$$

Hence

$$
\sum_{a<c}\|[b_a,b_c]\|_F^2
=3\|C\|^2+\frac12B^2-\operatorname{Tr}_W M^2.
\tag{4}
$$

The potential therefore becomes

$$
V=\tau\|C\|^2+\frac2{21}B^2-\frac27\operatorname{Tr}_W M^2,
\qquad \tau=\eta+\frac67=\frac32\kappa+\frac27.
\tag{5}
$$

Its profile gradient is $\nabla_{b_a}V=4L(M)b_a$, where

$$
L(M)=\tau J_C+\frac{2B}{21}I_W-\frac27M.
$$

Since $\operatorname{Ran}M=\operatorname{span}\{b_a\}$, stationarity is equivalent to

$$
\boxed{\quad
\left(M-\frac B3I_W-aJ_C\right)M=0,
\qquad a=\frac72\tau=1+\frac{21}{4}\kappa>4.
\quad}
\tag{6}
$$

The transpose of (6) shows $[M,J_C]=0$. On each occupied eigenspace of $J_C$, the corresponding eigenvalue of $M$ is $B/3+a\lambda$. Occupied eigenvalues are strictly positive; a zero coefficient is an unoccupied mode. This convention keeps every rank-degenerate case within the same classification. Euler homogeneity gives $4V=\sum_a\langle b_a,\nabla_{b_a}V\rangle=0$.

## Vanishing color moment

Suppose $C=0$ and $B>0$. Equation (6) gives

$$
M=\frac B3P,\qquad P^2=P=P^*,\qquad \operatorname{rank}P=3,
\qquad T(P)=0.
\tag{7}
$$

The identity operator on $W$ satisfies $T(I_W)=0$: in a trace-orthonormal basis, $\sum_A E_A^2=(5/3)I_3$. Thus $E=I_W-P$ is a rank-two projection with $T(E)=0$. Choose an orthonormal basis $A,D$ of its range. Applying (4) to this pair yields

$$
\|[A,D]\|_F^2
=\frac12(\operatorname{Tr}_W E)^2-\operatorname{Tr}_W E^2
=2-2=0.
$$

The real symmetric matrices $A,D$ commute and can be simultaneously diagonalized. They span the complete two-dimensional diagonal traceless subspace. Therefore $P$ is exactly the orthogonal projection onto its off-diagonal complement, up to color rotation. Conversely that projection satisfies $T(P)=0$, and (7) is stationary.

Every factorization $M=tP_O$ is obtained from (2) by a spatial rotation: the three coefficient rows form a scaled orthonormal three-frame in $\mathbb R^6$. The unused spatial directions allow the rotation to have determinant one. The color orbit of a Cartan plane has dimension three, since its normalizer is discrete; the spatial three-frame manifold has dimension $18-6=12$. With the scale parameter this gives dimension $3+12+1=16$.

For the representative (2), directly

$$
\sum_a b_a^2=tI_3,\qquad B=3t,\qquad
\sum_{a<c}\|[b_a,b_c]\|_F^2=\frac32t^2.
$$

The negative breathing term and the commutator term cancel in (1), and (6) proves that the complete gradient vanishes, rather than only its radial component.

## Distinct color eigenvalue

It remains to exclude $C\ne0$. By homogeneity normalize $B=1$, diagonalize $C=\operatorname{diag}(c_1,c_2,c_3)$, and set

$$
\sum_i c_i=0,\qquad s=\frac{\|C\|}{\sqrt6}>0.
$$

The three off-diagonal eigenvalues of $J_C$ are $-c_i/2$, where index $i$ labels the complementary coordinate pair. Its two diagonal-subspace eigenvalues are $\pm s$.

First assume the three $c_i$ are distinct. All five eigenvalues of $J_C$ are then distinct. Let $\epsilon_\pm,\epsilon_i\in\{0,1\}$ be their occupancies. The positive eigenvalues of $M$ on occupied modes are

$$
q_\pm=\frac13\pm as,\qquad q_i=\frac13-\frac a2c_i.
$$

Write

$$
e=\epsilon_++\epsilon_-,\qquad d=\epsilon_+-\epsilon_-,\qquad
m=\sum_i\epsilon_i,\qquad S=\sum_i\epsilon_i c_i,\qquad
k=1-\frac{ea}{6}-\frac{d}{18s}.
$$

The equation $T(M)=C$ and the trace normalization are exactly

$$
\left(k-\frac a4\epsilon_i\right)c_i
=-\frac{\epsilon_i}{6}+\frac m{18}-\frac{aS}{12},
\qquad
\frac{e+m}{3}+a\left(ds-\frac S2\right)=1.
\tag{8}
$$

To see the first equation, the two diagonal spectral projections satisfy $T(P_\pm)=\pm C/(6s)$, while the off-diagonal projection complementary to $i$ satisfies $T(P_i)=-(e_{ii}-I_3/3)/2$. These identities also account for the angular component of the self-consistency equation; a norm identity alone would not suffice.

There are four off-diagonal rank cases.

* If $m=0$, self-consistency forces $k=0$. The trace equation and positivity require only the positive diagonal mode, with $s=2/(3a)$; then $k=1-a/4$, forcing $a=4$.
* If $m=3$, then $S=0$. The trace equation requires no diagonal mode; the apparent negative-mode alternative has $q_-=0$ and is not occupied. Self-consistency gives $1-a/4=0$.
* If $m=1$, the two unoccupied color eigenvalues are unequal, so (8) forces $k=0$. Their equation then gives $c_{\mathrm{occupied}}=2/(3a)$, making its purported positive eigenvalue $q_i$ zero, a contradiction.
* If $m=2$, the two occupied color eigenvalues are unequal, so (8) forces $k=a/4$. Their common equation gives $S=-2/(3a)$. Their two positive masses already sum to one, so no diagonal mode is occupied. Hence $k=1$ and $a=4$.

Thus no nonzero $C$ with distinct color eigenvalues exists for $a>4$.

## Repeated color eigenvalue

Every remaining nonzero $C$ is uniaxial. Write

$$
C=c\operatorname{diag}(1,1,-2),\qquad c\ne0.
$$

The operator $J_C$ has three eigenspaces: the horizontal traceless symmetric $2\times2$ block $A$ of dimension two at eigenvalue $c$; the mixed $13,23$ block $H$ of dimension two at eigenvalue $-c/2$; and the axial line $D$ at eigenvalue $-c$. Thus

$$
M=q_A P_A+q_H P_H+q_D\epsilon P_D,
\qquad
q_A=\frac13+ac,\quad q_H=\frac13-\frac{ac}{2},\quad q_D=\frac13-ac,
\tag{9}
$$

where the projections select occupied subspaces, $k=\operatorname{rank}P_A\in\{0,1,2\}$, $\ell=\operatorname{rank}P_H\in\{0,1,2\}$, and $\epsilon\in\{0,1\}$.

Every unit vector in $A$ has square $\operatorname{diag}(1/2,1/2,0)$, independent of its direction. Consequently $T(P_A)=k\operatorname{diag}(1,1,-2)/6$, and $T(P_D)=-\operatorname{diag}(1,1,-2)/6$. In contrast, a rank-one $P_H$ produces a nonzero horizontal traceless component of $T(P_H)$. Neither other block can cancel that component. Positivity of its occupied coefficient therefore forces

$$
\ell\in\{0,2\}.
$$

For these two possibilities, put

$$
N=k+\ell+\epsilon,\qquad D_0=k-\ell/2-\epsilon,\qquad
H_0=k+\ell/4+\epsilon.
$$

The axial self-consistency and trace equations reduce to

$$
(6-aH_0)c=\frac{D_0}{3},\qquad
aD_0c=\frac{3-N}{3}.
\tag{10}
$$

These are a finite, exact rank calculation. The table records every case; entries that force an occupied coefficient to vanish are rejected by the occupancy convention.

| $k$ | $\ell$ | $\epsilon$ | Consequence of (10) for $c\ne0$ |
| --- | --- | --- | --- |
| 0 | 0 | 0 | Trace equation impossible |
| 1 | 0 | 0 | $a=4$, $c=1/6$ |
| 2 | 0 | 0 | $a=1$, $c=1/6$ |
| 0 | 0 | 1 | $a=4$, $c=-1/6$ |
| 1 | 0 | 1 | Trace equation impossible |
| 2 | 0 | 1 | Forces $c=0$ |
| 0 | 2 | 0 | $a=4$, $c=-1/12$ |
| 1 | 2 | 0 | $a=4$; remaining $c$ subject to positivity |
| 2 | 2 | 0 | $a=4$, $c=-1/12$, but $q_A=0$ |
| 0 | 2 | 1 | Forces $c=0$ |
| 1 | 2 | 1 | $a=4$, $c=1/12$, but $q_D=0$ |
| 2 | 2 | 1 | Trace equation impossible |

For example, when $D_0\ne0$, elimination gives

$$
a=\frac{6(3-N)}{H_0(3-N)+D_0^2},\qquad
c=\frac{3-N}{3aD_0},
$$

provided $N\ne3$; $N=3$ instead forces $c=0$. When $D_0=0$, the trace requires $N=3$, and the only surviving row has $H_0=3/2$, hence $a=4$.

No row allows $a>4$. This excludes every repeated-eigenvalue, nonzero-$C$ stratum and completes the classification (2).

## Full quartic consequence

The family is also a critical-zero family of the full scalar quartic at $s=c_{\mathrm{spin3}}=a_{\mathrm{spin1}}=0$. The established evenness in the negative-kinetic variables makes their first derivatives vanish on that plane. The central spatial rotation $-I\in\operatorname{SO}(6)$ reverses $b$ and fixes $s$. Therefore the homogeneous restriction $V_{40}(s,b)$ contains only degrees $(4,0)$, $(2,2)$, and $(0,4)$ in $(s,b)$, so its shear derivative vanishes at $s=0$ as well.

Thus the nonzero-sign cone estimates and regular-zero angular multiplier cannot by themselves cover the entire positive-kinetic angular sphere: the compact 15-dimensional critical link in (2) remains. This is an actual algebraic stratum of the complete scalar potential, not a failure of a numerical search. Its transverse operator, including the full Clifford term and the remaining normal variables, requires separate analysis.
