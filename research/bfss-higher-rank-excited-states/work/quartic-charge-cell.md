# Quartic charge cell

Date: 2026-10-14. Batch: 037. Status: an exact new shear–active-spin-one calculation for the supplied broken-gauge charge formula. The unit [ENTRY](../ENTRY.md) was read fully. The mode and time-profile conventions of [averaged cubic core](averaged-cubic-core.md) are accepted inputs; unchanged certificates were not rerun. The calculation below does not by itself derive the global quartic normal-form formula.

## Result

For the unnormalized profiles specified below, the corrected averaged broken-gauge charge is nonzero although its bare average vanishes. Its contribution under the supplied rule is

$$
\boxed{\qquad
-\frac\mu2d^{\mathsf T}G^{-1}d
=-\frac{32\mu}{3}u^2v^2.
\qquad}
\tag{1}
$$

This is a contribution to the quartic coefficient, not the complete effective quartic coefficient in this two-dimensional cell.

## Profile

Use $(T_i)_{jk}=-i\epsilon_{ijk}$, $X_{0i}=qT_i$, and

$$
q'=r,\qquad r'=-2q^3,\qquad r^2+q^4=1.
\tag{2}
$$

All inner products of matrix triples are $\langle U,V\rangle=\sum_i\operatorname{Tr}(U_iV_i)$. An overline denotes the full-period time average. Set

$$
Z_i=uS_{ij}T_j+vqr A_i,
\qquad S=\operatorname{diag}(1,-1,0),
\tag{3}
$$

$$
A_1=E_{13}+E_{31},\qquad A_2=E_{23}+E_{32},\qquad
A_3=\operatorname{diag}(-2/3,-2/3,4/3).
\tag{4}
$$

For a real symmetric traceless Hermitian gauge generator $\xi$, define

$$
t_{\xi,i}=i[\xi,T_i],\qquad
G(\xi,\zeta)=\sum_i\operatorname{Tr}(t_{\xi,i}t_{\zeta,i}).
\tag{5}
$$

The single relevant generator is

$$
\xi_*=E_{12}+E_{21},\qquad
t_{\xi_*}=(A_1,-A_2,\operatorname{diag}(-2,2,0)),
\qquad G(\xi_*,\xi_*)=12.
\tag{6}
$$

In this five-dimensional generator space $G(\xi,\zeta)=6\operatorname{Tr}(\xi\zeta)$. For example the ordered basis

$$
\operatorname{diag}(1,-1,0),\quad
\operatorname{diag}(1,1,-2),\quad
E_{12}+E_{21},\quad E_{13}+E_{31},\quad E_{23}+E_{32}
\tag{7}
$$

has Gram matrix $\operatorname{diag}(12,36,12,12,12)$.

## Force projection

The prescribed quadratic force is

$$
(C_Z)_i=\sum_j\left(
[Z_j,[Z_j,X_{0i}]]+[Z_j,[X_{0j},Z_i]]
+[X_{0j},[Z_j,Z_i]]\right).
\tag{8}
$$

Direct matrix multiplication gives the coefficient of $uv$:

$$
[uv]C_Z=q^2r\left(
-4A_1,\;4A_2,\;\operatorname{diag}(8,-8,0)
\right)
=-4q^2r\,t_{\xi_*}.
\tag{9}
$$

Thus the entire cross force lies in this broken-gauge triple, and

$$
\langle t_\xi,[uv]C_Z\rangle
=-4q^2r\,G(\xi,\xi_*).
\tag{10}
$$

The $u^2$ and $v^2$ terms have zero projection onto these real symmetric gauge triples: their color matrices are imaginary antisymmetric, whereas $t_\xi$ is real symmetric. Accordingly they produce no further term in the charge covector considered here.

On this gauge block the stipulated Jacobi operator is $J=-\partial_t^2-2q^2$. From (2),

$$
Jr=4q^2r,\qquad \overline{qr}=0.
\tag{11}
$$

The periodic kernel is the accepted gauge Jacobi solution $q$; $r$ is orthogonal to it. Thus the orthogonal pseudoinverse has

$$
J^\dagger[uv]C_Z=-r\,t_{\xi_*}.
\tag{12}
$$

The source is also orthogonal to the kernel because $\overline{q^3r}=0$.

## Charge correction

Using the supplied convention,

$$
d_\xi=\overline{\langle Z',i[\xi,Z]\rangle}
-2\overline{\langle i[\xi,X_0'],J^\dagger C_Z\rangle}.
\tag{13}
$$

The bare cross charge for $\xi_*$ is

$$
\langle Z',i[\xi_*,Z]\rangle
=4uv(qr)'=4uv(r^2-2q^4).
\tag{14}
$$

It averages to zero. The other entries also average to zero, and the pure square bare terms vanish. Since $i[\xi,X_0']=r t_\xi$, (12) yields

$$
d_\xi=2uv\,\overline{r^2}\,G(\xi,\xi_*).
\tag{15}
$$

Averaging $(qr)'=r^2-2q^4$ and the energy identity in (2) gives $\overline{r^2}=2/3$. Therefore

$$
d_\xi=\frac43uv\,G(\xi,\xi_*),
\qquad
d=(0,0,16uv,0,0)^{\mathsf T}
\tag{16}
$$

in basis (7). Consequently

$$
d^{\mathsf T}G^{-1}d
=\frac{16}{9}u^2v^2G(\xi_*,\xi_*)
=\frac{64}{3}u^2v^2,
\tag{17}
$$

which proves (1). In particular, discarding the charge correction solely because the bare average in (14) vanishes misses this negative term.

The profile norms without their temporal factors are $\|S_{ij}T_j\|^2=4$ and $\|A\|^2=20/3$. If amplitudes $U,V$ instead multiply the corresponding trace-normalized profiles, then $u=U/2$, $v=\sqrt{3/20}\,V$, and the same contribution is $-2\mu U^2V^2/5$.

The displayed matrices, projection, Gram matrix, and bare charge were computed with exact rational SymPy arithmetic via `uv run --with sympy`. Equations (6), (9), and (14) give the finite matrix calculation explicitly; the remaining steps use only (2) and the stipulated charge formula.
