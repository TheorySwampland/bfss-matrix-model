# Observation of the common color-invariant sector

The thirty-sixth batch strengthens this observation from the invariant sector to the whole auxiliary cap $\mathcal C\le\kappa_\rho d^2/4$, with squared actual low-spectral norm $C_{\rho,b}e^{-c_\rho N^{3/2}}$. See the [full Casimir row](core-color-casimir.md) and [spectral-filter proof](core-color-filter.md). The present color-average identities remain inputs with their original scope.

## Result

Let $d=N^2-1$, $D=9d$, and $N\ge3$. The simultaneous $SO(d)$ action rotates all color-coordinate vectors and all sixteen fermion color copies. It contains the physical adjoint $SU(N)$ action. Let $P_0$ be its invariant projection on the angular Hilbert space. This is a test projection inside the physical space; the interacting Hamiltonian is not asserted to have the larger color symmetry.

For the actual global physical spectral projection $\Pi_E=\mathbf1_{[0,E]}(H_N)$, there is a rank-independent constant such that

$$
\boxed{
\|\mathbf1_{\{r\le R\}}P_0\Pi_E\|
\le C\left(
\frac{R^6}{d^3}
+\frac{R^3\sqrt N}{d^2}
+\frac1d
\right),
\qquad
E\le\frac{(D-2)^2}{64R^2}.
}
\tag{1}
$$

At the natural radius $R=\rho\mathfrak s_N$, $\mathfrak s_N=\sqrt d\,N^{-1/6}$, and $E=b/(2N)$, this gives

$$
\boxed{
\|\mathbf1_{\{r\le\rho\mathfrak s_N\}}P_0\Pi_{b/(2N)}\|
\le C_{\rho,b}N^{-1}.
}
\tag{2}
$$

The same estimate holds for the complete low Dirichlet spectral subspace on the ball of that radius, without the last term of (1). In particular its probability in the larger color-invariant sector is $O(N^{-2})$.

This is stronger than a high energy for a form restricted to that sector: it bounds the sector's component in actual low vectors while keeping the coupling to its orthogonal complement. It applies to all Spin(9) types and both fermion parities. The positive and negative common kinetic families in [Common kinetic highest weight](core-joint-highest-weight.md) and [Actual angular mean](core-angular-mean.md) lie in this sector and inherit the observation.

The proof uses two angular column estimates:

$$
\boxed{
P_0vP_0=v_0P_0,\qquad
\|(v-v_0)P_0\|\le\frac{4\sqrt5}{d-1},
\qquad
P_0FP_0=0,\qquad
\|FP_0\|\le8\sqrt{3N}.
}
\tag{3}
$$

Here $H_N=K+r^4v+rF$, $K=-\Delta/2$, and $F$ is the angular Yukawa multiplier. The scalar average $v_0$ is defined below. Its fluctuation in (3) is smaller than its order-$N^{-1}$ mean by one power of $N$. No low spectral multiplicity, radial mass capture or positive-atom exclusion is inferred. These are direct thirty-fifth-batch derivations, pending independent review.

## Color action and mean

Write the unit angular configuration as $n=(n_1,\ldots,n_9)$ with $n_i\in\mathbb R^d$ and $\sum_i|n_i|^2=1$. A color rotation acts by $n_i\mapsto Rn_i$ and by the same orthogonal matrix on the color index of each real fermion. Its Clifford implementation descends to $SO(d)$: the sixteen identical copies make the sign around its nontrivial fundamental loop positive. It preserves fermion parity and commutes with spatial Spin(9).

Averaging this unitary action defines $P_0$ on the ambient angular space. Since the adjoint gauge group is a subgroup, its range is physical and it restricts to an orthogonal projection on the physical space. An arbitrary color rotation need not preserve the entire physical subspace; this is not required for the ambient averaging construction or its restriction.

For a scalar multiplier $g$, its compression to this invariant sector is its color-orbit average:

$$
P_0gP_0=g_0P_0,\qquad
g_0(n)=\int_{SO(d)}g(Rn)\,dR.
\tag{4}
$$

The canonical potential is

$$
v(n)=\frac12\sum_{i<j}\|[n_i,n_j]\|_{\rm HS}^2.
\tag{5}
$$

The already derived [color average](core-potential-multiplicity.md#color-average) gives

$$
v_0(n)=\frac{N}{d-1}
\sum_{i<j}\left(
|n_i|^2|n_j|^2-(n_i\cdot n_j)^2
\right),
\qquad
0\le v_0\le\frac{4N}{9(d-1)}.
\tag{6}
$$

The commutator in (5) uses the fixed physical Lie algebra after the color vectors have been rotated. No general $SO(d)$ rotation is treated as a Lie-algebra automorphism.

For $u=P_0u$, equivariance of its fermion value makes its pointwise norm color invariant. Consequently

$$
\|(v-v_0)u\|^2
=\int_{S^{D-1}}\sigma_v(n)^2|u(n)|^2\,dn,
\qquad
\sigma_v(n)^2=
\int_{SO(d)}|v(Rn)-v_0(n)|^2\,dR.
\tag{7}
$$

This formula handles arbitrary spinor-valued invariant sections, not only scalar invariant polynomials.

## Fourth adjoint moment

A stronger gradient average improves the crude bound $|\nabla v|^2\le8v$. Choose a trace-orthonormal basis $T_a$ of traceless Hermitian $N$ by $N$ matrices. Its completeness identities are

$$
\sum_aT_aXT_a=\operatorname{Tr}(X)I-X/N,
\qquad
\sum_aT_a^2=(d/N)I.
\tag{8}
$$

Let $Y=\sum_a y_aT_a$ be uniformly distributed on the unit sphere of this real $d$-dimensional space. The spherical fourth moment

$$
\mathbb E(y_ay_by_cy_e)
=\frac{\delta_{ab}\delta_{ce}
+\delta_{ac}\delta_{be}
+\delta_{ae}\delta_{bc}}{d(d+2)}
\tag{9}
$$

and (8) give

$$
\begin{aligned}
\mathbb E\operatorname{Tr}Y^4
&=\frac{2d^2/N-d/N}{d(d+2)}
=\frac{2d-1}{N(d+2)}.
\end{aligned}
\tag{10}
$$

Indeed the two adjacent contractions each contribute $d^2/N$, and the crossed contraction contributes $-d/N$.

If $\lambda_1,\ldots,\lambda_N$ are the eigenvalues of $Y$, the fourth power of its adjoint action has trace

$$
\operatorname{Tr}_{\rm ad}(\operatorname{ad}_Y^4)
=\sum_{a,b}(\lambda_a-\lambda_b)^4
=2N\operatorname{Tr}Y^4+6(\operatorname{Tr}Y^2)^2.
\tag{11}
$$

Zero eigenvalues on the Cartan subspace cause no change to this formula. Thus

$$
\boxed{
\mathbb E\operatorname{Tr}_{\rm ad}(\operatorname{ad}_Y^4)
=\frac{10(d+1)}{d+2}<10.
}
\tag{12}
$$

The notation in (11) uses the self-adjoint complex commutator action; equivalently it is the trace of the square of $T_Y^*T_Y$ for the real skew action $T_Y=i[Y,\cdot]$.

Now fix two real color vectors $x,y$. Conditional on $Ry$, the perpendicular component of $Rx$ is uniform on its orthogonal sphere; its parallel component is killed by the double commutator. With $x_\perp=x-(x\cdot y)y/|y|^2$ when $y\ne0$, (12) gives the exact average

$$
\boxed{
\int_{SO(d)}
\|[Ry,[Ry,Rx]]\|_{\rm HS}^2\,dR
=
\frac{10(d+1)}{(d-1)(d+2)}
|y|^4|x_\perp|^2.
}
\tag{13}
$$

Both sides are zero for $y=0$. Conditional uniformity remains valid for $SO(d)$ because $d\ge8$.

## Potential fluctuation

Differentiating (5) in the ambient configuration space gives

$$
\nabla_{n_i}v=\sum_{j\ne i}[n_j,[n_j,n_i]].
\tag{14}
$$

There are at most eight terms for each spatial label. Equation (13), Cauchy--Schwarz in that fixed sum, and $\sum_i|n_i|^2=1$ imply

$$
\begin{aligned}
\int_{SO(d)}|\nabla v(Rn)|^2\,dR
&\le
\frac{80(d+1)}{(d-1)(d+2)}
\sum_{i,j\ne i}|n_j|^4
\left|n_i-\frac{n_i\cdot n_j}{|n_j|^2}n_j\right|^2\\
&\le\frac{80(d+1)}{(d-1)(d+2)}.
\end{aligned}
\tag{15}
$$

The summands with $n_j=0$ are interpreted as zero. In the second line we bounded the perpendicular component by $|n_i|$ and used $\sum_j|n_j|^4\le1$.

Normalize the color rotation fields by $R_{ab}=E_{ab}-E_{ba}$, $a<b$, and denote them by $\mathcal L^c_{ab}$. The exterior-product bound gives, at every configuration of norm one,

$$
\sum_{a<b}|\mathcal L^c_{ab}v|^2
=\left|\sum_i n_i\wedge\nabla_{n_i}v\right|^2
\le|\nabla v|^2.
\tag{16}
$$

For this normalization the nonconstant $SO(d)$ Casimir is at least $d-1$. To fix the constant directly, an integral dominant highest weight has Casimir $\sum_j\lambda_j(\lambda_j+d-2j)$; the vector weight gives $d-1$. For every nontrivial representation descending to $SO(d)$, $\lambda_1\ge1$, and the remaining terms are nonnegative, including the square of the final possibly signed weight in even dimension. Decomposing the finite polynomial $R\mapsto v(Rn)$ into these color representations proves its Poincaré inequality without a dimension factor.

Applying that inequality to (16) and using (15) gives

$$
\boxed{
\sigma_v(n)^2
\le
\frac{80(d+1)}{(d-1)^2(d+2)}
\le\frac{80}{(d-1)^2}.
}
\tag{17}
$$

Equations (7) and (17) prove the potential column in (3). Since $v_0$ preserves the invariant sector, $(I-P_0)vP_0=(v-v_0)P_0$ exactly.

## Yukawa column

Use the actual Yukawa normalization from [Yukawa coefficient row](core-low-degree-yukawa.md). If $n^a\in\mathbb R^9$ is the spatial vector at color $a$, put

$$
T_{bc}(z)=i\psi_b^{\mathsf T}\gamma(z)\psi_c,
\qquad b<c.
\tag{18}
$$

Diagonalizing the real symmetric matrix $\gamma(z)$ gives sixteen commuting terms, each of norm $|z|/2$. Therefore $\|T_{bc}(z)\|\le8|z|$.

For $a<b<c$, define the Hermitian three-form coefficient

$$
Y_{abc}(n)=T_{bc}(n^a)-T_{ac}(n^b)+T_{ab}(n^c),
\qquad
F(n)=\sum_{a<b<c}f_{abc}Y_{abc}(n).
\tag{19}
$$

The factor in (19) agrees with $F_{Ia}=\mathcal J(\gamma^I\otimes A_a)$ and the ordered structure-constant convention $\sum_{a,b,c}f_{abc}^2=2Nd$. Operator Cauchy--Schwarz and (18) give the full-fiber row bound

$$
\begin{aligned}
\sum_{a<b<c}Y_{abc}^2
&\le3\sum_a\sum_{\substack{b<c\\b,c\ne a}}
T_{bc}(n^a)^2\\
&\le96(d-1)(d-2)I.
\end{aligned}
\tag{20}
$$

Under the combined color action the fixed tensor $f$ rotates as a three-form. Its mean is zero, while its covariance is

$$
\int_{SO(d)}(Rf)_{abc}(Rf)_{a'b'c'}\,dR
=\frac{2N}{(d-1)(d-2)}
\delta_{(abc),(a'b'c')}
\tag{21}
$$

on increasing triples. This follows from invariance of the third exterior power and $\sum_{a<b<c}f_{abc}^2=Nd/3$. At $d\ge8$ there is no additional invariant tensor of the required six indices. Averaging the square in (19) and using (20) yields

$$
\int_{SO(d)}F_{Rf}(n)^2\,dR\le192N I.
\tag{22}
$$

Equivariance of an invariant angular section now proves $\|FP_0\|\le\sqrt{192N}$, and the zero mean proves $P_0FP_0=0$. This calculation was also derived independently in the new joint-constraint task. It does not use a special fermion vacuum or a restricted Spin(9) type.

## Physical low-window observation

Put $Q_0=I-P_0$. The free kinetic operator commutes with $P_0$. On its range define the nonnegative diagonal operator

$$
H_0=P_0H_NP_0
=K+r^4v_0.
\tag{23}
$$

Here and below the diagonal identity first holds on the compact smooth form core. The right side supplies its Friedrichs realization. The off-diagonal coefficient is locally bounded, with

$$
\left\|\mathbf1_{\{r\le L\}}Q_0H_NP_0\right\|
\le
\frac{4\sqrt5 L^4}{d-1}
+8\sqrt{3N}L
=:\beta_L.
\tag{24}
$$

The same bound holds for the adjoint row. This keeps the complete coupling of the actual Hamiltonian to $Q_0$.

Choose a smooth radial cutoff $\chi$ equal to one on $r\le R$, supported in $r\le2R$, and with $|\nabla\chi|\le C/R$. Let $\Psi=\Pi_E f$, $w=P_0\Psi$, and $A=\chi P_0\Pi_E$. The local projected equation and scalar IMS give

$$
q_{H_0}[\chi w]
=
\operatorname{Re}\langle\chi w,\chi P_0H_N\Psi\rangle
-\operatorname{Re}\langle\chi w,
\chi P_0H_NQ_0\Psi\rangle
+\frac12\|(\nabla\chi)w\|^2.
\tag{25}
$$

This identity requires no separate global finite kinetic or quartic moment for $\Psi$. The bounded spectral window is in the local elliptic domain; angular color averaging preserves local Sobolev regularity, and the compact cutoff justifies (25). Equivalently one may first use local smooth approximation and then pass in the compact form domain.

Vector-valued Hardy and $v_0\ge0$ yield

$$
q_{H_0}[\chi w]\ge g_R\|Af\|^2,
\qquad
g_R=\frac{(D-2)^2}{32R^2}.
\tag{26}
$$

For $\|f\|=1$, the first term of (25) is bounded by $E\|Af\|\,\|A\|$, since $\chi P_0H_N\Pi_E=A(H_N\Pi_E)$. The second is at most $\beta_{2R}\|Af\|$ by (24). Taking a sequence of unit vectors approaching $\|A\|$ therefore gives

$$
(g_R-E)\|A\|^2
\le\beta_{2R}\|A\|+C/R^2.
\tag{27}
$$

When $E\le g_R/2$, solving this quadratic inequality proves

$$
\|A\|
\le\frac{2\beta_{2R}}{g_R}
+\frac{C}{R\sqrt{g_R}}
\le C\left(
\frac{R^6}{d^3}
+\frac{R^3\sqrt N}{d^2}
+\frac1d
\right).
\tag{28}
$$

This is an operator-norm argument on the entire low spectral range; it does not estimate eigenvectors one at a time or incur their multiplicity.

Since $\chi=1$ on the target ball, (28) proves (1). Substituting $R=\rho\sqrt d\,N^{-1/6}$ gives

$$
\frac{R^6}{d^3}=\frac{\rho^6}{N},
\qquad
\frac{R^3\sqrt N}{d^2}=\frac{\rho^3}{\sqrt d},
\qquad
d^{-1}=O(N^{-2}),
\tag{29}
$$

which proves (2). The energy premise holds for every fixed $\rho,b$ at sufficiently large $N$.

On a Dirichlet ball, $P_0$ preserves the form domain and the proof uses $\chi=1$ directly. Hardy gives $(D-2)^2/(8R^2)$ in place of $g_R$, the coupling is $\beta_R$, and there is no cutoff error. This proves the stated Dirichlet version of (1).

## Consequence and scope

Both previously constructed common kinetic families are invariant under combined color $SO(d)$. If $P_{\mathcal U}$ projects onto either family or any subspace of $\operatorname{Ran}P_0$, then

$$
\|\mathbf1_{\{r\le\rho\mathfrak s_N\}}
P_{\mathcal U}\Pi_{b/(2N)}\|
\le C_{\rho,b}N^{-1},
\qquad
\|P_{\mathcal U}\Pi_{b/(2N)}^D\|
\le C_{\rho,b}N^{-1}.
\tag{30}
$$

Thus their large scalar-potential multiplicities have uniformly small overlap with the actual low core, even after interaction with every complementary angular direction is allowed. This does not say that all common kinetic endpoints are color invariant, or that the complement has small dimension.

The new mechanism is concentration of the fixed Lie-algebra tensor under auxiliary color rotation. It supplies a small off-diagonal column around a positive diagonal sector. The projection is not a new conserved symmetry or a replacement for physical gauge invariance. The result leaves the original full physical space, global norm capture, radial low-level count and exact positive point-spectrum question unchanged.
