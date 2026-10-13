# Actual angular mean and its negative endpoint

The thirty-eighth-batch [common-variance calculation](core-common-variance.md) supplies the missing negative-family lower potential moment, $\mu^-_{k,N}\ge4N/(9d+4k+34)$, and upgrades its restricted radial lower bound to all radii. It also gives the exact dual harmonic raising-row description of the negative endpoint without claiming Kelvin completeness. The full constant physical space has a separate positive averaged centered-variance bound.

## Result

The thirty-fifth-batch [color observation](core-color-observation.md) bounds the actual low-state component of both common kinetic families by $O(N^{-1})$ in norm inside a fixed natural-radius ball, retaining their coupling to the physical complement. The [joint-constraint identity](core-joint-constraint.md) separately controls invariant-scalar transversality and the Yukawa image of any common kinetic endpoint satisfying the potential constraint. The angular mean and endpoint constructions below retain their scope; no full low radial count follows.

The mean of the sixteen free angular charges retains a mixed color and spatial tensor term. The physical SU(N) constraint removes only the embedded adjoint part of the color contraction; it does not reduce the mean to the total Spin(9) Casimir. The exact positive expression is instead the Fischer norm of the joint free differential row.

There is also an explicit physical common negative branch. Applying all sixteen free derivatives to the scalar Kelvin transform of the preceding highest-weight family gives a nonzero angular space $\mathcal U_k^-$ with

$$
\begin{gathered}
d=N^2-1,\qquad D=9d,\qquad a=(D-1)/2,\\
\ell=2k+16,\qquad
A_\alpha|_{\mathcal U_k^-}=(1-a-\ell)I
\quad(\alpha=1,\ldots,16),\\
\mathcal U_k^-\simeq V_{Le_1}^{\operatorname{Spin}(9)},
\qquad L=2(k+d),\\
\boxed{\dim\mathcal U_k^-=
\frac{(2L+7)(L+6)!}{7!\,L!}\asymp N^{14}
\quad(k\asymp d).}
\end{gathered}
\tag{1}
$$

The norm density of every vector in this space is invariant under common color rotations. Consequently its scalar-potential compression is bounded by $4N/[9(d-1)]$. Thus a large low scalar-potential count occurs on the common negative branch as well as on the common positive branch constructed in [Common kinetic highest weight](core-joint-highest-weight.md).

These are angular statements. The homogeneous exterior function used to construct (1) is singular and is not square integrable at the origin. Restriction to a fixed natural annulus with this angular space has a large centrifugal energy. Neither endpoint family is a low BFSS state or an exact positive atom. The following thirty-fourth-batch derivations are pending independent review.

## Exact mean

For an orthonormal real charge-label basis, let

$$
\Gamma_{ib}^{\alpha}
=\sqrt2\sum_\beta\theta_\beta^b\gamma^i_{\beta\alpha},
\qquad
D_\alpha=\sum_{i,b}\Gamma_{ib}^{\alpha}\partial_{x_i^b},
\qquad
X_\alpha=\sum_{i,b}\Gamma_{ib}^{\alpha}x_i^b.
\tag{2}
$$

On homogeneous angular harmonics of degree $\ell$, put $\tau=a+\ell$. The actual polar convention gives

$$
A_\alpha=\tau-X_\alpha D_\alpha,
\qquad D_\alpha^2=\Delta,
\qquad
\{D_\alpha,D_\beta\}=2\delta_{\alpha\beta}\Delta.
\tag{3}
$$

The first equality is an equality on the polynomial realization of that fixed harmonic degree. Averaging the Clifford coefficient yields

$$
\frac1{16}\sum_\alpha
\Gamma_{ia}^{\alpha}\Gamma_{jb}^{\alpha}
=\frac18\sum_{\beta,\gamma}
\theta_\beta^a\theta_\gamma^b
(\gamma^i\gamma^j)_{\beta\gamma}.
\tag{4}
$$

The scalar diagonal in (4) cancels the Euler term $\ell$ in (3). The remaining terms can be written using Hermitian angular generators. Define

$$
\begin{aligned}
L_{ia,jb}&=-i(x_i^a\partial_{x_j^b}-x_j^b\partial_{x_i^a}),\\
L^c_{ab}&=\sum_iL_{ia,ib},
&J^c_{ab}&=-i\sum_\beta\theta_\beta^a\theta_\beta^b
\quad(a<b),\\
L^{ij}_{ab}&=\tfrac12(L_{ia,jb}+L_{ib,ja}),
&S^{ij}_{ab}&=-\tfrac i4(\theta^a)^{\mathsf T}\gamma^{ij}\theta^b
\quad(i<j).
\end{aligned}
\tag{5}
$$

Both tensors in the last line are symmetric in $a,b$. Splitting (4) into $i=j$ and $i\ne j$, and antisymmetrizing the orbital coordinate pair, proves

$$
\boxed{
\overline A=a+\frac18\sum_{a<b}J^c_{ab}L^c_{ab}
+\frac12\sum_{i<j,a,b}S^{ij}_{ab}L^{ij}_{ab}.
}
\tag{6}
$$

Let $S^F_{ij}=\sum_aS^{ij}_{aa}$ and $L^B_{ij}=\sum_aL^{ij}_{aa}$ be the ordinary total fermion and boson Spin(9) generators. Write $S^{0,ij}_{ab}=S^{ij}_{ab}-\delta_{ab}S^F_{ij}/d$, and similarly for $L^0$. Then

$$
\boxed{
\overline A=a+\frac18J^c\cdot L^c
+\frac1{2d}S^F\cdot L^B
+\frac12\sum_{i<j,a,b}S^{0,ij}_{ab}L^{0,ij}_{ab}.
}
\tag{7}
$$

The trace term is $(C_{\rm tot}^{\operatorname{Spin}(9)}
-C_B^{\operatorname{Spin}(9)}-C_F^{\operatorname{Spin}(9)})/(4d)$ in the convention $C=\sum_{i<j}J_{ij}^2$. The last term is not included in that Casimir expression.

There is a direct physical witness that the mixed term survives. Let $\Omega$ be the gauge-invariant vacuum polarized by $\operatorname{im}(\gamma^1+i\gamma^2)$ and set

$$
f(X)=\operatorname{Tr}(X_3^2-X_4^2).
\tag{8}
$$

The vector-valued harmonic polynomial $f\Omega$ is physical. Its bosonic color generators vanish identically. Evaluate at $x_1=e_1$, $x_3=e_2$, with all other spatial vectors zero and two distinct orthonormal color directions. Every $L^B_{ij}f$ vanishes there, while $L^{13}_{12}f=L^{13}_{21}f=-i$. The mixed term in (7) therefore has value

$$
-iS^{13}_{12}\Omega
=-\frac14(\theta^1)^{\mathsf T}\gamma^{13}\theta^2\Omega\ne0.
\tag{9}
$$

To see nonvanishing, $\gamma^{13}$ anticommutes with $\gamma^{12}$ and is invertible. Its restriction pairs the polarized spinor eigenspace nondegenerately with its complementary eigenspace, producing a nonzero two-creation component in the two distinct colors. This argument uses a gauge-invariant polynomial section; the chosen evaluation point need not be gauge fixed.

## Physical color constraint

Use the orthonormal basis $R_{ab}=E_{ab}-E_{ba}$ of $\mathfrak{so}(d)$ for the inner product $-\operatorname{Tr}(RS)/2$. The adjoint embedding has coefficient vectors $-f_{Aab}$ and

$$
\sum_{a<b}f_{Aab}f_{Bab}=N\delta_{AB}.
\tag{10}
$$

If $G_B^A$ and $G_F^A$ are the corresponding physical color generators, the normalized embedded generators are $G_B^A/\sqrt N$ and $G_F^A/\sqrt N$. Complete them by orthonormal generators indexed by $r\perp\operatorname{ad}\mathfrak{su}(N)$. On the physical space $(G_B^A+G_F^A)u=0$, bosonic and fermionic generators commute, so

$$
J^c\cdot L^c\,u
=-\frac1N C_B^{SU(N)}u+\sum_{r\perp\operatorname{ad}}J_r^cL_r^c\,u.
\tag{11}
$$

Thus the identified gauge contribution to $\overline A$ is $-C_B^{SU(N)}/(8N)$, while the orthogonal color contraction and the mixed tensor in (7) remain. At $N=2$ the orthogonal color part is empty, but the mixed tensor witness (9) still applies.

The obstruction to a larger diagonal Casimir can also be seen before restriction. Let $S,T$ be symmetric, noncommuting color matrices. Orbital skew matrices $S\otimes J_{12}$ and $T\otimes J_{34}$ commute because their spatial planes are disjoint. Their fermion coefficient images contain $S\otimes\gamma^{12}$ and $T\otimes\gamma^{34}$, whose commutator is

$$
[S,T]\otimes\gamma^{1234}\ne0.
\tag{12}
$$

Hence the coefficient map from orbital rotations to the fermion bilinears in (6) is not a Lie representation when $d\ge2$. An ordinary diagonal $\mathfrak{so}(9d)$ Casimir cannot be obtained by treating it as one. This does not exclude every other possible identity after gauge restriction; (9)--(11) specify the actual terms that such an identity would have to handle.

## Positive differential row

In the Fischer inner product on polynomials, multiplication by a coordinate is adjoint to its derivative. On harmonic degree $\ell$, the adjoint of $D_\alpha$ is harmonic projection of $X_\alpha$. For $p$ harmonic,

$$
\Delta(X_\alpha D_\alpha p)=2D_\alpha^2p=0,
\tag{13}
$$

so no projection is needed on this image. Equation (3) gives the exact nonnegative identity

$$
\boxed{
\tau-\overline A=\frac1{16}\sum_\alpha D_\alpha^*D_\alpha.
}
\tag{14}
$$

The same identity holds in Gaussian measure of covariance $I$, since there $D_\alpha^*=X_\alpha-D_\alpha$ and $D_\alpha^2p=0$. For covariance $I/2$, the coefficient of the squared derivative row is instead $1/32$. In normalized spherical measure the quadratic-form identity reads

$$
\langle p,(\tau-\overline A)p\rangle_{S}
=\frac1{16(D+2\ell-2)}
\sum_\alpha\|D_\alpha p\|_{S,\ell-1}^2.
\tag{15}
$$

The factor follows from the ratio of successive Gaussian radial moments. For $\ell=0$ the derivative row is zero.

Thus the positive extreme eigenspace of the mean is exactly the common monogenic kernel. In conjunction with

$$
S_A=(\tau-\overline A)(\tau-1+\overline A),
\tag{16}
$$

this identifies the two possible kinetic-variance endpoints, but supplies no uniform gap above them. All operators above preserve the finite harmonic-degree realization and the combined gauge action; their angular closures are orthogonal degree sums with smooth physical angular polynomials as cores.

## Common negative construction

Use the positive-family seed

$$
p_k(X)=\left[\operatorname{Tr}(X_1+iX_2)^2\right]^k,
\qquad m=2k,\qquad g(X)=r^{2-D}.
\tag{17}
$$

Its scalar Kelvin transform is $r^{2-D-2m}p_k(X)\Omega$, harmonic away from the origin. Scalar Kelvin transformation alone is not asserted to preserve the free Dirac equations. Apply the full ordered derivative product:

$$
U_k(X)=D_1D_2\cdots D_{16}
\left(r^{2-D-2m}p_k(X)\Omega\right).
\tag{18}
$$

Constant-coefficient differentiation and the anticommutators in (3) give $D_\alpha U_k=0$ for every $\alpha$ on $r>0$, since moving that derivative through the product produces $\Delta$ on a harmonic input. The function is harmonic and homogeneous of degree $2-D-m-16$.

Nonvanishing needs an argument. For every homogeneous harmonic polynomial $h_m$,

$$
h_m(\partial)g
=c_{D,m}\,r^{2-D-2m}h_m(X),
\qquad
c_{D,m}=(-2)^m\left(\frac{D-2}{2}\right)_m\ne0.
\tag{19}
$$

This is obtained by differentiating the radial power and using harmonicity to remove trace contractions. Therefore (18) is $c_{D,m}^{-1}$ times the constant-coefficient operator with vector-valued symbol

$$
\mathcal W(p)=p_k(p)D_1(p)\cdots D_{16}(p)\Omega
\tag{20}
$$

applied to $g$. Choose the complex covector whose first color has spatial component $e_1$, whose second color has component $ie_3$, and whose other colors vanish. Then $p\cdot p=0$ and $p_k(p)=1$.

Relative to $J=\gamma^{12}$, the creation projection of $D_\alpha(p)$ uses $\gamma^1$ from the first color and $i\gamma^3$ from the second. The first map sends the $+i$ charge-label eigenspace of $J$ isomorphically to eight creation directions; the second sends its $-i$ eigenspace isomorphically to eight creation directions in the other color. Their sixteen-dimensional exterior product is nonzero. Hence the top sixteen-creation component of $\mathcal W(p)$ is nonzero.

In particular $\mathcal W$ is not divisible by $p\cdot p$. Its top harmonic component $H_{m+16}$ is nonzero. Fischer decomposition and $\Delta g=0$ eliminate the other components in (20), yielding

$$
U_k(X)=\frac{c_{D,m+16}}{c_{D,m}}\,
r^{2-D-2(m+16)}H_{m+16}(X).
\tag{21}
$$

Set $\ell=m+16$ and restrict $H_\ell$ to the sphere. Its exterior homogeneous extension has exponent $2-D-\ell$. The free polar equation therefore gives

$$
A_\alpha H_\ell
=[a+2-D-\ell]H_\ell
=(1-a-\ell)H_\ell
\qquad\text{for every }\alpha.
\tag{22}
$$

Every free charge commutes with combined color rotations, so (18) is gauge invariant. The ordered product is Spin(9) invariant: its sixteen labels transform by a real orthogonal matrix of determinant one, and their Clifford volume product transforms by that determinant. Kelvin transformation also commutes with rotation. The nonzero map (18) consequently intertwines the irreducible positive seed orbit of highest weight $2(k+d)e_1$ with one irreducible copy of the same type. Sixteen odd Clifford factors preserve fermion parity. This proves all statements in (1).

## Potential count and radial scope

The positive seed is invariant under combined $SO(d)$ color rotations, including their fermion action. This invariance is preserved by Kelvin transformation, every $D_\alpha$, and the Spin(9) orbit. Thus $|u(n)|^2$ is a common-color invariant function for every $u\in\mathcal U_k^-$.

The color average already proved in [Potential multiplicity](core-potential-multiplicity.md#color-average) is

$$
\int_{SO(d)}v(Rn)\,dR
=\frac{N}{d-1}\sum_{i<j}
\left(|n_i|^2|n_j|^2-(n_i\cdot n_j)^2\right).
\tag{23}
$$

For the spatial Gram matrix $G$, $\operatorname{Tr}G=1$ and $\operatorname{Tr}G^2\ge1/9$, so the sum in (23) is $(1-\operatorname{Tr}G^2)/2\le4/9$. Consequently

$$
0\le P_{\mathcal U_k^-}vP_{\mathcal U_k^-}
=\mu^-_{k,N}P_{\mathcal U_k^-}
\le\frac{4N}{9(d-1)}P_{\mathcal U_k^-}.
\tag{24}
$$

The scalar equality follows from Spin(9) irreducibility. Min--max therefore gives at least $\dim\mathcal U_k^-$ scalar-potential levels below this threshold after compression to the full physical degree-$2k+16$ common negative branch. No value for $\mu^-_{k,N}$, nor for the negative family's full potential variance, is asserted here.

All vectors have fixed even ordinary degree, so the diagonal Yukawa compression vanishes. The actual Hamiltonian form restricted to this angular space is

$$
\frac12\int\|\Phi'\|^2\,dr+
\int\left[
\frac{(a+\ell)(a+\ell-1)}{2r^2}
+\mu^-_{k,N}r^4
\right]\|\Phi\|^2\,dr.
\tag{25}
$$

On any fixed natural annulus with outer radius $\rho\mathfrak s_N$, its centrifugal term alone is at least $c_\rho N^{7/3}$ for $k\asymp d$. The singular extension (18) is not used as a full-space trial. These large angular endpoint spaces therefore do not determine the small spectrum of the interacting radial system. The mixed mean tensor, approximate joint constraints, outgoing mean energy and genuine radial dynamics remain in the count problem.
