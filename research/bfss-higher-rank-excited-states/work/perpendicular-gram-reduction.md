# Perpendicular Gram reduction

Date: 2026-10-14. Batch: 041. Status: exact Gram decomposition, full scalar Hessian on the perpendicular critical cone, and signed stationary spin-three quartic; new algebra awaits independent review. The unit [ENTRY](../ENTRY.md) was reread in full. The accepted [perpendicular quartic](nonlinear-mixed-polarization.md#full-perpendicular-configuration-quartic), [mixed coefficient](perpendicular-positive-channel.md#mixed-coefficient), [pure spin-three quartic](active-spin-three-quartic.md), and [weighted operator](weighted-quartic-core-operator.md) are inputs. The companion [critical-stratum classification](perpendicular-critical-stratum.md) identifies every nonzero perpendicular critical point; the [flat-tube estimate](perpendicular-flat-tube.md) addresses its quantum neighborhood separately.

## Result

The perpendicular quartic is an indefinite quadratic form in the positive semidefinite color Gram operator. Its nonzero critical cone consists of the rank-three off-diagonal projector family classified in the companion note. At every point of this cone, the **complete 45-dimensional scalar Hessian has 16 positive, 6 negative, and 23 zero eigenvalues**. Three negative directions belong to the positive-kinetic perpendicular block and are therefore hyperbolic normal directions. The other three belong to the negative-kinetic active spin-one block.

The normal perpendicular Hessian is invertible with signature $(11,3)$. Its signed stationary Schur correction to the active spin-three quartic is also indefinite: it is negative on diagonal color moments and positive on off-diagonal color moments in the critical projector's Cartan frame. Thus the proposed mechanism in which every massive transverse direction is a confining oscillator fails. This conclusion comes from an explicit mixed Hessian block that cannot be discarded.

These are scalar algebraic statements. They do not remove any derivative or fermion matrix from the quantum operator, and they do not construct an approximate eigenvalue.

## Gram decomposition

Let $W=\operatorname{Sym}_0(3,\mathbb R)$ with the trace inner product and choose a trace-orthonormal basis $E_A$, $1\leq A\leq5$. Write the six perpendicular matrices as columns of a $5\times6$ matrix $B$, and define

$$
M=BB^*,\qquad n=\operatorname{Tr}_W M=\sum_\alpha\operatorname{Tr}b_\alpha^2,
\qquad C_0=T_0(M)=\left(\sum_\alpha b_\alpha^2\right)_0.
\tag{1}
$$

For an arbitrary symmetric operator on $W$,

$$
T_0(M)=\left(\sum_{A,B}M_{AB}E_AE_B\right)_0,
\qquad T_0^*Z=J_Z,
\qquad J_ZX=\frac12(ZX+XZ)-\frac13\operatorname{Tr}(ZX)I_3.
\tag{2}
$$

The exact contraction $T_0T_0^*=7I_W/12$ gives the orthogonal decomposition into color spins zero, two, and four:

$$
M=M_0+M_2+M_4,\qquad
M_0=\frac n5I_W,\qquad
M_2=\frac{12}{7}J_{C_0},\qquad
M_4=M-M_0-M_2.
\tag{3}
$$

In particular, $\|M_2\|^2=12\|C_0\|^2/7$ and $T_0(M_4)=0$. Polarization of the traceless $3\times3$ trace identity gives

$$
\begin{aligned}
\sum_{\alpha<\gamma}\|[b_\alpha,b_\gamma]\|_F^2
&=3\|C_0\|^2+\frac12n^2-\operatorname{Tr}_W M^2\\
&=\frac32\|M_0\|^2+\frac34\|M_2\|^2-\|M_4\|^2.
\end{aligned}
\tag{4}
$$

Consequently the complete pure perpendicular quartic is

$$
\boxed{\quad
V_\perp(b)=\langle M,LM\rangle
=\frac4{21}\|M_0\|^2
+\left(\frac{7\eta}{12}+\frac3{14}\right)\|M_2\|^2
-\frac27\|M_4\|^2,
\quad}
\tag{5}
$$

where

$$
\eta=\frac32\kappa-\frac47,\qquad
\tau=\eta+\frac67=\frac32\kappa+\frac27,
\qquad
L(M)=-\frac27M+\frac{2n}{21}I_W+\tau J_{C_0}.
\tag{6}
$$

The spin-two eigenvalue in (5) is also $7\kappa/8-5/42$. The accepted inequality $\kappa>4/7$ makes the spin-zero and spin-two coefficients strictly positive, while the spin-four coefficient is negative. The factors $M\geq0$ remain essential; the three irreducible components are not independent positive semidefinite variables.

Differentiating with respect to the original profiles yields

$$
\nabla_B V_\perp=4L(M)B,
\qquad
\nabla_B V_\perp=0\quad\Longleftrightarrow\quad L(M)M=0.
\tag{7}
$$

This is stationarity in all thirty perpendicular variables. Homogeneity then implies $V_\perp=0$. It is stronger than the vanishing of the quartic on one ray.

## Critical representative

Use the orthogonal splitting $W=O\oplus D$, where

$$
O=\operatorname{span}(O_1,O_2,O_3),\qquad
(O_1,O_2,O_3)=\frac1{\sqrt2}(e_{23}+e_{32},e_{31}+e_{13},e_{12}+e_{21}),
$$

and $D$ is the diagonal traceless plane. The representative is

$$
b_4=\sqrt t\,O_1,\qquad b_5=\sqrt t\,O_2,\qquad
b_6=\sqrt t\,O_3,\qquad b_7=b_8=b_9=0,
\qquad t>0.
\tag{8}
$$

Here

$$
M=tP_O,\qquad C_0=0,\qquad n=3t,\qquad
L(M)=\frac{2t}{7}P_D,
\tag{9}
$$

so (7) holds. The [classification](perpendicular-critical-stratum.md) proves that every nonzero critical point has this form up to color and spatial rotation. Its cone has dimension sixteen: one scale, three color directions, and twelve spatial three-frame directions. With the norm convention of (1), its radius is $r=\sqrt{3t}$.

The representative is a critical point of the full scalar quartic at $s=c=a=0$. Its first derivatives in the remaining blocks vanish by the established parity restrictions. The mixed coefficients needed for its full Hessian are

$$
V_{c^2b^2}=\alpha\operatorname{Tr}(C_0Q_c),\qquad
\alpha=\frac{36\mu}{5},\qquad
V_{a^2b^2}=-\frac{8\mu}{25}n\|a\|^2,
\qquad Q_c=(\operatorname{Tr}C_iC_j)_{ij}.
\tag{10}
$$

In particular the entire spin-three Hessian vanishes because $C_0=0$, while the active spin-one Hessian is $-48\mu t/25$ times the identity.

## Full Hessian

All eigenvalues below are relative to the positive trace metric on the configuration coordinates; the kinetic signs are applied afterwards. Divide the Hessian by $t$ and write

$$
\beta=\frac{\kappa-4/7}{4}>0,
\qquad
\lambda_\pm=\frac{5\tau}{3}-\frac87
\pm\frac1{21}\sqrt{1225\tau^2-336\tau+576}.
\tag{11}
$$

The complete spectrum is

| Block | Subspace | Dimension | Hessian divided by $t$ |
| --- | --- | ---: | ---: |
| $s$ | Diagonal shear | 2 | $2+3\kappa/2$ |
| $s$ | Off-diagonal shear | 3 | $2+5\kappa/2$ |
| $c$ | Entire spin-three block | 7 | $0$ |
| $a$ | Entire spin-one block | 3 | $-48\mu/25$ |
| $b$ | Tangent to the critical cone | 16 | $0$ |
| $b$ | Diagonal occupied shape | 2 | $2\tau-16/7=12\beta$ |
| $b$ | Coupled positive normal branch | 3 | $\lambda_+$ |
| $b$ | Coupled negative normal branch | 3 | $\lambda_-$ |
| $b$ | Unused spatial, diagonal color block | 6 | $8/7$ |

For the perpendicular calculation, take $t=1$ and write a variation in row blocks $O,D$ and column blocks occupied, unused:

$$
X=\begin{pmatrix}A&B_1\\ C&D_1\end{pmatrix},
\qquad A,B_1\in\mathbb R^{3\times3},\quad C,D_1\in\mathbb R^{2\times3}.
$$

If $\dot M=B_*X^*+XB_*^*$ at (8), the exact quadratic coefficient is

$$
q_b(X)=\tau\|T_0(\dot M)\|^2
+\frac2{21}(\operatorname{Tr}\dot M)^2
-\frac27\|\dot M\|^2
+\frac47(\|C\|^2+\|D_1\|^2).
\tag{12}
$$

The Hessian is twice this quadratic form. The trace of $A$, its three antisymmetric coordinates, all nine coordinates of $B_1$, and three color-rotation coordinates in $C$ form its sixteen-dimensional kernel. The remaining diagonal traceless part of $A$ gives $12\beta$, and $D_1$ gives $8/7$.

Crucially, the symmetric off-diagonal part of $A$ and the three complementary normal coordinates in $C$ contribute to the **same** off-diagonal components of $T_0(\dot M)$. In orthonormal coordinates their three identical coupled Hessian blocks are

$$
\boxed{\quad
H_{\mathrm{pair}}=
\begin{pmatrix}
2\tau-16/7&-2\tau\sqrt{2/3}\\
-2\tau\sqrt{2/3}&4\tau/3
\end{pmatrix},\qquad
\det H_{\mathrm{pair}}=-\frac{64\tau}{21}<0.
\quad}
\tag{13}
$$

Their eigenvalues are precisely $\lambda_-<0<\lambda_+$. Treating the two diagonal entries in (13) as independent positive modes would miss this coupling and incorrectly infer confinement of every massive perpendicular mode. The exact calculation rejects that mechanism.

For the shear, the accepted mixed coefficient at (8) reduces to

$$
V_{s^2b^2}=t\left[
\left(2+\frac{3\kappa}{2}\right)\operatorname{Tr}S^2
+\kappa\operatorname{Tr}S_{\mathrm{off}}^2\right],
\qquad \|s\|^2=2\operatorname{Tr}S^2,
\tag{14}
$$

which gives the first two rows. The parity restrictions establishing (10) also exclude mixed Hessian blocks among $s,c,a,b$ at the representative.

Thus the perpendicular signature is $(11,3,16)$ and the complete signature is $(16,6,23)$. The kinetic coefficients in $\tfrac12gD^2$ are $g_s=1$, $g_c=-\mu$, $g_a=-3\mu/2$, and $g_b=1/2$. Consequently only the three negative perpendicular eigenvalues have opposite kinetic and potential signs among the massive modes. The smooth negative normal bundle has rank three and is uniformly separated from zero on the compact critical link; its Hessian eigenvalue at radius $r$ is $r^2\lambda_-/3$. This supplies the bundle used by the companion tube argument.

## Signed stationary quartic

Keep $s=a=0$ and fix a nonzero critical profile $B_*$. Let $H_b$ be its perpendicular Hessian, $N$ the orthogonal complement of its tangent kernel, and

$$
T:X\longmapsto\delta C_0=T_0(B_*X^*+XB_*^*),
\qquad Q_{c,0}=Q_c-\frac{\operatorname{Tr}Q_c}{3}I_3.
$$

The map $T$ vanishes on the tangent kernel. Expanding the exact potential to the order relevant when $X=O(c^2)$ gives

$$
V_4(0,c,0,B_*+X)
=\frac12\langle X,H_bX\rangle
+\alpha\langle Q_{c,0},TX\rangle
+\frac92\|Q_{c,0}\|^2
+O_{B_*}(\|X\|^3+\|c\|^2\|X\|^2).
\tag{15}
$$

Because $H_b|_N$ is invertible, its normal stationarity equation has the solution

$$
X_{\mathrm{stat}}=-\alpha H_b^\dagger T^*Q_{c,0}+O_{B_*}(\|c\|^4),
\tag{16}
$$

where the dagger denotes the inverse on $N$ and zero on the tangent kernel. This is a saddle stationarity calculation, not a minimum. The exact contraction in the trace-orthonormal color splitting $O\oplus D$ is independent of $t$:

$$
\boxed{\quad
TH_b^\dagger T^*
=\frac1{2\tau}P_O+\frac1{12\beta}P_D.
\quad}
\tag{17}
$$

Substitution into (15) gives the quartic coefficient of the stationary value,

$$
\boxed{\begin{aligned}
V_{c,\mathrm{stat}}^{(4)}
={}&\left(\frac92-\frac{54\mu^2}{25\beta}\right)
\|(Q_{c,0})_D\|^2\\
&+\left(\frac92-\frac{324\mu^2}{25\tau}\right)
\|(Q_{c,0})_O\|^2.
\end{aligned}}
\tag{18}
$$

The accepted coarse bounds $0.45<\mu<0.46$ and $0.72<\kappa<0.74$, already weaker than the previous batch's recorded enclosures, prove that the first coefficient is negative and the second positive. At the accepted approximate constants they are about $-7.13$ and $2.53$.

Both signs occur for actual spin-three profiles. The axial harmonic cubic $2z^3-3zx^2-3zy^2$ has a nonzero diagonal $Q_{c,0}$. Rotating its axis to $(1,1,1)/\sqrt3$ makes $Q_{c,0}$ purely off-diagonal in the fixed Cartan frame. Thus (18) is indefinite even after restricting to color moments realized by harmonic cubic tensors.

Equation (18) does not define an effective quantum operator. The normal saddle directions have no oscillator ground state to project onto, the tangent and spin-three derivatives remain, and the linear Clifford term $\mathcal F_r(B_*+X)$ is still present. No conclusion about the full minimal operator's real approximate-point spectrum follows from stationary substitution.

## Computation certificate

The new [exact SymPy script](perpendicular-gram-certificate.py) was executed with

```sh
uv run --with sympy python research/bfss-higher-rank-excited-states/work/perpendicular-gram-certificate.py
```

Its [saved standard output](perpendicular-gram-certificate.txt) records successful exact assertions for (3)–(6), the critical projector, the complete thirty-variable perpendicular Hessian, the determinant in (13), the contraction (17), and the shear mass-metric eigenvalues. The script solves $H_bZ=T^*$ exactly; although the linear solve allows arbitrary kernel components, contraction by $T$ removes them and produces the unique quantity (17). The active spin-one and spin-three rows use the established mixed formula (10); the script prints those consequences without claiming a fresh independent matrix derivation of them.

No accepted old certificate was rerun. The full operator remains

$$
\mathcal K_4=\frac12|D_s|^2-\frac\mu2|D_c|^2
-\frac{3\mu}{4}|D_a|^2+\frac14|D_b|^2
+\mathcal V_4(s,c,a,b)+\mathcal F_1(s)+\mathcal F_r(b)
$$

on the inherited equivariant minimal domain. The [companion flat-tube estimate](perpendicular-flat-tube.md) uses the negative normal bundle while retaining this complete operator; its analytic proof is separate from the algebraic certificate here.
