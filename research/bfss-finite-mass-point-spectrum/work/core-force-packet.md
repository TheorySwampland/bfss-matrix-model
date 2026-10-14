# Scalar force on the true packet

## Result

The actual sixteen BFSS charges control the scalar force more strongly than the pointwise force inequality. This removes the remaining scalar-derivative loss from the fixed-polynomial image estimate.

Use the true full physical Dirichlet operator on a fixed natural ball or annulus, retaining all rotation types and both fermion parities. Put

$$
\begin{gathered}
d=N^2-1,\qquad h=d^{-1},\qquad s=\sqrt{d/N},\qquad
x=|y|,\qquad \omega=y/x,\\
v(y)=\frac12\sum_{i<j}\|[y_i,y_j]_{\mathfrak g}\|_{\rm HS}^2,
\qquad V(\omega)=s^2v(\omega),\\
L=-h^2\Delta_y+2xf+2x^4V,\qquad
\Pi_\eta=\mathbf1_{[0,\eta]}(L).
\end{gathered}
\tag{1}
$$

Here the same letter $v$ denotes the homogeneous quartic polynomial and its restriction to the unit sphere; thus $v(y)=x^4v(\omega)$. The real color bracket is $[X,Y]_{\mathfrak g}=-i(XY-YX)$, and the color basis is trace-orthonormal.

For every physical form vector supported in $x\le\rho$, the following homogeneous force estimate holds:

$$
\boxed{
\bigl\|\,|\nabla_y(s^2v(y))|u\bigr\|^2
\le C_\rho\left(s^2q_L[u]+s\|u\|^2\right).
}
\tag{2}
$$

No spectral premise or angular restriction is needed in (2). Its proof uses the actual physical charge identity $\|Q_\alpha u\|^2=q_L[u]$ and a cancellation after summing all sixteen charge labels.

For every fixed integer $m\ge1$ and fixed $E_0<\infty$, the entire true packet obeys

$$
\boxed{
\sup_{\substack{u\in\operatorname{Ran}\Pi_\eta\\\|u\|=1}}
\bigl\|x^{-1}V^{m-1}|\nabla_SV|u\bigr\|^2
\le C_{m,E_0}(s^2\eta+s),
\qquad 0\le\eta\le E_0.
}
\tag{3}
$$

Consequently,

$$
\boxed{
\|L^{1/2}V^m\Pi_\eta\|^2
\le\eta\left(\|V^m\Pi_\eta\|^2+\frac{C_{m,E_0}}{Nd}\right)
+C_{m,E_0}h^2s.
}
\tag{4}
$$

The error $h^2s=1/(d^{3/2}\sqrt N)=O(h^{7/4})$ is smaller than the original mass window $\varepsilon=b/(dN^{4/3})\asymp h^{5/3}$. At that window its ratio to $\varepsilon$ is $O_b(N^{-1/6})$. This improves the preceding scalar error $(Nd)^{-1}=O(h^{3/2})$.

Together with the [sharp Yukawa commutator column](core-yukawa-mass-image.md), (3) also gives, for every fixed polynomial $p$ in the commuting multipliers $V,f$,

$$
\boxed{
\|L^{1/2}p(V,f)\Pi_\eta\|^2
\le C_{p,E_0}(\eta+h^{7/4}).
}
\tag{5}
$$

These are forty-first-batch derivations, pending independent review. They concern full physical images and do not give exact invariance of the original spectral interval, a multiplicity bound, or a positive spectral atom.

## Actual Cartesian charge

Write $c(z)=\sqrt2\,\theta(z)$ for real fermion coefficient vectors, so $c(z)^*=c(z)$ and $c(z)^2=|z|^2I$. Let $\gamma^1,\ldots,\gamma^9$ be the real symmetric sixteen-dimensional gamma matrices. On the fermion coefficient space $\mathfrak{su}(N)\otimes\mathbb R^{16}$ define

$$
\begin{aligned}
(E\xi)^a&=\sum_i y_i^a\gamma^i\xi,
& E_j&=\partial_jE,\\
A&=\sum_i\operatorname{ad}_{y_i}\otimes\gamma^i,
& A_j&=\partial_jA,\\
(b\xi)^a&=-\sum_{i<j}[y_i,y_j]_{\mathfrak g}^a\gamma^{ij}\xi,
& B&=s b.
\end{aligned}
\tag{6}
$$

The coordinate index is $j=(i,a)$. In these conventions $A$ and each $A_j$ are real skew. The normalized actual Cartesian charge is

$$
Q_\alpha=-ih\sum_jc(E_je_\alpha)\partial_j+c(Be_\alpha),
\qquad \|Q_\alpha u\|^2=q_L[u]
\tag{7}
$$

on the physical form domain. This is the Cartesian form of the [actual radial charge](radial-charge-profile.md#actual-radial-operator), after its natural-radius and energy rescaling. The physical restriction removes the Gauss term in the square; no positivity outside that restriction is used.

Clifford contraction and the color Jacobi identity give

$$
\boxed{
AE=-2b,\qquad Ab=G,
\qquad
(G\xi)^a=\sum_i (\partial_{y_i^a}v)\gamma^i\xi.
}
\tag{8}
$$

For the second identity, expand $Ab=-\sum_{k,i<j}\operatorname{ad}_{y_k}[y_i,y_j]_{\mathfrak g}\,\gamma^k\gamma^i\gamma^j$. Terms with three distinct spatial indices cancel by Jacobi. The repeated-index terms give $-\sum_j[y_j,[y_j,y_i]_{\mathfrak g}]_{\mathfrak g}=\partial_{y_i}v$. In particular,

$$
\sum_{\alpha=1}^{16}|Ge_\alpha|^2=16|\nabla_yv|^2.
\tag{9}
$$

Define the odd Hermitian multiplier

$$
T_\alpha=c(Me_\alpha),\qquad M=A^2B=sA^2b=-\frac s2A^3E.
\tag{10}
$$

It is a polynomial gauge-invariant multiplier, so it preserves the physical constraint and the zero Dirichlet trace. Its boundedness on a fixed ball is only needed at each fixed rank.

## Cancellation of the differential part

For $j=(i,a)$, the coefficient of $\partial_j$ in $\sum_\alpha\{Q_\alpha,T_\alpha\}$ is proportional to

$$
\sum_\alpha\langle E_je_\alpha,Me_\alpha\rangle
=\operatorname{tr}_{16}((\gamma^i)^TM^a)=0.
\tag{11}
$$

Indeed $A^2$ has gamma grades zero and two, while $b$ has grade two. Thus $M^a$ has only grades zero, two and four; multiplication by $\gamma^i$ has odd grade at most five, whose trace vanishes in this gamma representation. This is an identity at every configuration.

Put

$$
D=\sum_jE_j(\partial_jM)^T.
\tag{12}
$$

The scalar coefficient $\operatorname{tr}D$ vanishes by differentiating (11), since the $E_j$ are constant. Expansion of the anticommutator therefore gives the exact multiplication identity

$$
\boxed{
\sum_{\alpha=1}^{16}\{Q_\alpha,T_\alpha\}
=-ih\,c^TDc-32s^2|\nabla_yv|^2I.
}
\tag{13}
$$

Here $c^TDc$ means the quadratic fermion expression in a fixed orthonormal coefficient basis. Only the skew part of $D$ contributes, because its symmetric part contributes $\operatorname{tr}D=0$. The scalar term follows from

$$
2\sum_\alpha\langle Be_\alpha,A^2Be_\alpha\rangle
=-2s^2\sum_\alpha|Ab e_\alpha|^2
=-32s^2|\nabla_yv|^2.
\tag{14}
$$

No derivative of the state remains in (13). Keeping all sixteen labels is essential to (11).

## Complete derivative tensor

The derivative term in (13) has a finite algebraic reduction. Define the real symmetric coefficient matrix

$$
K=\sum_{i<j}\operatorname{ad}_{[y_i,y_j]_{\mathfrak g}}\otimes\gamma^{ij}
\tag{15}
$$

and, for a sixteen-by-$16d$ matrix $Z$, put $\mathcal T(Z)=\sum_jE_jZA_j$. With the tensor order in (6), direct color contraction and the gamma identity

$$
\sum_{i=1}^9\gamma^i\gamma^{i_1\cdots i_k}\gamma^i
=(-1)^k(9-2k)\gamma^{i_1\cdots i_k}
\tag{16}
$$

give

$$
\mathcal T(E^T)=7A,\qquad
\mathcal T(b^T)=-5K,\qquad
\mathcal T(G^T)=7A(\nabla v).
\tag{17}
$$

For example, for a matrix-valued coefficient $R=(R^a)_a$, the color contraction is

$$
\mathcal T(R^T)
=-\sum_a\operatorname{ad}_{T_a}\otimes
\left(\sum_i\gamma^i(R^a)^T\gamma^i\right).
\tag{18}
$$

Inserting the grade-one coefficient $E$, the skew grade-two coefficient $b$, and the grade-one coefficient $G$ proves (17). Also $\sum_jE_jE_j^T=9I$.

Differentiate the last expression for $M$ in (10), transpose each term, and use $E^TA=2b^T$, $E^TA^2=-2G^T$. The result is

$$
\begin{aligned}
D
&=\frac s2\left[
\mathcal T(E^TA^2)+\mathcal T(E^TA)A
+\mathcal T(E^T)A^2+9A^3\right]\\
&=s\left[8A^3-5KA-7A(\nabla v)\right].
\end{aligned}
\tag{19}
$$

Thus its relevant skew part is

$$
\boxed{
D_{\rm sk}=s\left[8A^3-\frac52(KA+AK)-7A(\nabla v)\right].
}
\tag{20}
$$

Every derivative of $M$ has been retained. In particular, the linear coefficient $A(\nabla v)$ is necessary; it is absorbed using the force itself below.

On $x\le\rho$, the actual color normalization gives

$$
\|A\|\le6\rho,\qquad
\|A\|_{\rm HS}^2=32N x^2,\qquad
\|K\|_{\rm HS}^2=64Nv(y).
\tag{21}
$$

The third equality uses orthogonality of the gamma bivectors and the adjoint Casimir $2N$. Since $v(y)\le C\rho^4$, Schatten inequalities give

$$
\|A^3\|_1+\|KA\|_1+\|AK\|_1
\le C_\rho N.
\tag{22}
$$

For the first term use $\|A^3\|_1\le\|A\|\|A\|_{\rm HS}^2$; for the others use the product of the two Hilbert--Schmidt norms.

For any real skew matrix $S$, the Clifford quadratic satisfies $\|-ic^TSc\|\le\|S\|_1$. The last term of (20) admits the stronger actual Yukawa estimate: in the normalization $\mathcal J(S)=-(i/4)c^TSc$,

$$
\|\mathcal J(A(Z))\|\le4\sqrt{2Nd}\,|Z|.
\tag{23}
$$

This is the established pointwise Yukawa bound applied to the real nine-tuple $Z=\nabla v$. Equations (20)--(23), together with $hsN=s^{-1}$ and $hs\sqrt{Nd}=1$, imply

$$
\boxed{
\left|\langle u,-ihc^TDcu\rangle\right|
\le\frac{C_\rho}{s}\|u\|^2
+C\int|\nabla v|\,|u|^2.
}
\tag{24}
$$

This estimate does not replace the complete fermion module by a trace average.

## Force estimate

Set $z=s\||\nabla v|u\|$ and $n=\|u\|$. Because $M=sA(Ab)=sAG$, (9) and (21) give

$$
\sum_\alpha\|T_\alpha u\|^2
=\int\sum_\alpha|Me_\alpha|^2|u|^2
\le C_\rho z^2.
\tag{25}
$$

Pair (13) with $u$. Symmetry of the Cartesian charge on the Dirichlet form core, followed by Cauchy--Schwarz and (7), bounds the anticommutator pairing by $C_\rho q_L[u]^{1/2}z$. Equation (24) then yields

$$
32z^2
\le C_\rho q_L[u]^{1/2}z
+\frac{C_\rho}{s}n^2+\frac Cs zn.
\tag{26}
$$

Since $s\ge1$ for $N\ge2$, Young's inequality proves

$$
z^2\le C_\rho\left(q_L[u]+s^{-1}n^2\right).
\tag{27}
$$

Multiplication by $s^2$ is exactly (2).

The proof begins on smooth physical tests, where (13) is a polynomial differential identity. At each fixed rank, $T_\alpha$ and its derivatives are bounded on the compact domain and preserve the physical zero-trace form space. Form approximation therefore extends (26)--(27) to that space. No invariance of a self-adjoint Dirichlet operator domain under a charge is used. The same estimate holds for compactly supported physical form vectors of the global operator.

## Weighted angular force

On an annulus bounded away from zero, homogeneity gives

$$
|\nabla_y(s^2v(y))|^2
=x^6\left(16V(\omega)^2+|\nabla_SV(\omega)|^2\right).
\tag{28}
$$

Apply (2) to $w=V^{m-1}u$. The already established [scalar image and moment estimate](core-scalar-image.md#full-moment-and-scalar-image) gives, for unit $u\in\operatorname{Ran}\Pi_\eta$,

$$
\|w\|\le C_{m,E_0},\qquad
q_L[w]\le C_{m,E_0}\left(\eta+\frac1{Nd}\right).
\tag{29}
$$

For $m=1$, the energy bound is simply $q_L[u]\le\eta$. Since $s^2/(Nd)=N^{-2}\le s$, equations (2), (28) and (29) prove (3) on an annulus. This use of the preceding, weaker scalar image theorem is not circular: it is used only to supply the energy of the weighted input to the new universal force inequality.

On a ball, choose a sufficiently small fixed $a>0$ inside the forbidden inner region supplied by the [uniform scalar observation](core-scalar-image.md#uniform-observation-for-a-full-packet). Let $\chi=0$ for $x\le a/2$ and $\chi=1$ for $x\ge a$. The scalar charge product rule and (29) give

$$
q_L[\chi V^{m-1}u]\le C_{m,E_0}\left(\eta+\frac1{Nd}\right).
\tag{30}
$$

Apply (2) and (28) to this vector to control the contribution from $x\ge a$. For the inner contribution use the established exponentially small inverse-radius observation, the pointwise bound $|\nabla_SV|^2\le8s^2V$, and $V\le Cs^2$:

$$
\bigl\|\mathbf1_{\{x\le a\}}x^{-1}V^{m-1}|\nabla_SV|u\bigr\|^2
\le C_ms^{4m}\bigl\|\mathbf1_{\{x\le a\}}x^{-1}u\bigr\|^2
\le C_{m,E_0}s^{4m}e^{-cd}.
\tag{31}
$$

This is smaller than the bound in (3). The cutoff can be chosen inside a slightly larger forbidden ball where the inverse-radius observation is valid. Thus (3) holds on the ball as well.

Finally, scalar IMS and the whole-packet spectral term give

$$
q_L[V^mu]
\le\eta\|V^m\Pi_\eta\|^2\|u\|^2
+m^2h^2\|x^{-1}V^{m-1}|\nabla_SV|u\|^2.
\tag{32}
$$

Since $h^2s^2=(Nd)^{-1}$, (3) and (32) prove (4).

## Mixed image and joint constraint

For a fixed real polynomial $p(V,f)$, use the exact matrix multiplier identity from [the polynomial image theorem](core-yukawa-packet.md). Differentiating the scalar coefficient contributes fixed sums of the weighted force in (3), because $f$ is uniformly bounded. The Yukawa derivative column has a uniform bound with fixed potential weights. The only matrix commutator is between the Yukawa factors and their derivatives; scalar derivatives commute with every factor. The [sharp full Yukawa column](core-yukawa-mass-image.md#actual-yukawa-column) bounds this commutator by $C_p(Nd)^{-1/2}$ with fixed potential weights.

The scalar moments and inverse-radius moments control those weights. Hence the three derivative costs are bounded by

$$
C_p h^2(s^2\eta+s),\qquad C_p h^2,
\qquad C_p\frac h{\sqrt{Nd}}.
\tag{33}
$$

Here $h^2s=h/\sqrt{Nd}=O(h^{7/4})$, and $h^2s^2\eta=(Nd)^{-1}\eta\le C\eta$. The spectral term has the same whole-packet operator bound as before. This proves (5); complex polynomials follow by separating real and imaginary parts.

Substituting (5) into the unchanged exact charge pairing of [the joint multiplier constraint](core-packet-constraint.md#exact-charge-pairing) improves that theorem to

$$
\boxed{
\|p(V,f)(f+2x^3V)\Pi_\eta\|
\le C_{p,E_0}(\eta+h^{7/4})^{1/4}.
}
\tag{34}
$$

At the original mass window this is $O(h^{5/12})$, replacing $O(h^{3/8})$. The signed Yukawa and upper-potential consequences there improve accordingly. These remain necessary constraints on the actual packet, with no assertion that the pointwise joint relation has no physical realization.

For every fixed $A>0$, (5) also gives full spectral capture

$$
\|\mathbf1_{(A\varepsilon,\infty)}(L)p(V,f)\Pi_\varepsilon\|^2
\le\frac{C_{p,b}}A\left(1+O_b(N^{-1/6})\right).
\tag{35}
$$

The capture occurs in a fixed enlargement of the mass window. Neither (34) nor (35) separates the full centered-charge norms or bounds the dimension of the surviving coupled angular space.

## Forty-second-batch continuation

The [forty-second-batch resolution theorem](core-mass-scale-resolution.md) extends the weighted force and mixed-image estimates to compact observation of the actual global packet, then constructs a growing joint mass-scale frame. The [interior mixed-charge theorem](core-centered-transport.md) uses the weighted force on full charge images, and the [potential-frame theorem](core-potential-frame-frequency.md) uses the universal compact force directly. Their remaining centered and scalar-coercivity requirements are explicit.

## Forty-fifth-batch continuation

The [configuration-dependent force theorem](core-balanced-force.md) sharpens the universal bound by retaining $m(y)=(\sum_i\|y_i\|_{\rm op}^2)^{1/2}$. Its scalar localization keeps the transition norm and only first derivatives. The [frequency-local constraint](core-configuration-frequency.md) uses this gain on actual packet vectors without assuming invariance of a low spectral interval under the cutoff.
