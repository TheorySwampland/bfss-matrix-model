# Binary metric compression divergence

Date: 2026-10-25. Batch: 100. The [entry](../ENTRY.md) was read in full for this batch. This note evaluates the remaining real divergence in compression of the direct slow-metric correction. Its value is $270/m^5$. It is additional to the $288/m^5$ quadratic-form term in [the section metric calculation](binary-direct-section-metric.md), and separate from converting the resulting slow divergence-form operator to Weyl form.

## Compression identity

Let $I(b)$ be the normalized quadratic fast section, with its exact zero Berry connection, and let $\delta G_{ab}$ be the real scalar metric correction. Put
$$
K^{\mathrm{dir}}_{ab}=\frac12\langle I,\delta G_{ab}I\rangle,\qquad
w_a=\sum_b\langle I,\delta G_{ab}\nabla_bI\rangle.
$$
The scalar vector $w$ is real. Direct application of the ordered operator gives
$$
\boxed{
\frac12 I^*p_a\delta G_{ab}p_bI
=p_aK^{\mathrm{dir}}_{ab}p_b
+\frac12\langle\nabla_aI,\delta G_{ab}\nabla_bI\rangle
-\frac12\partial_aw_a.
}
\tag{1}
$$
This fixes the sign of the requested term. Although $w=0$ at the scalar base, its first derivative cannot be discarded. The separate Weyl lower term is $+\partial_a\partial_bK^{\mathrm{dir}}_{ab}/4$; it is not evaluated or included in this note.

The metric is independent of neutral fermions and separates from the fast fermion determinant. Its contribution to $w$ is therefore purely bosonic: the exact determinant connection is zero. For a normalized real Gaussian with frequency $\Omega$, write
$$
\delta G_{ab}=y^{\mathsf T}F_{ab}y,\qquad
\nabla_b\phi=\left(\frac14\operatorname{tr}(\Omega^{-1}\Omega_b)
-\frac12y^{\mathsf T}\Omega_by\right)\phi.
$$
Gaussian covariance then gives the exact formula
$$
\boxed{
w_a=-\frac14\sum_b
\operatorname{tr}\left(F_{ab}\Omega^{-1}\Omega_b\Omega^{-1}\right).
}
\tag{2}
$$
Symmetrizing $F_{ab}$ in its two normal indices has no effect on this trace.

## Scalar-base derivative

Use $K_c=\operatorname{ad}_{\mathbb R}(q_c)|_{\mathfrak f}$ for the three child colors and the canonical center color, and $J=K_E/\sqrt{3/2}$ as in the [direct density calculation](binary-direct-density-gauge.md). At the scalar point, $\Omega=mI$. For a transverse coordinate $a=(i,c)$ and another transverse coordinate $b=(j,d)$,
$$
F_{ab}:\quad
\delta G_{ab}=\frac3{m^2}(K_cY_i)^{\mathsf T}K_dY_j.
\tag{3}
$$
If $b$ is longitudinal, $F_{ab}=0$ at that point. Conversely the first frequency derivative is zero in a transverse direction, while
$$
\Omega_{ed}=-J K_d
\tag{4}
$$
in a longitudinal direction. This proves $w=0$.

Differentiate (2) first. Every term in which a derivative hits an inverse $\Omega^{-1}$ vanishes, since $F_{ab}\Omega_b=0$ in the relevant spatial blocks. Hence
$$
\partial_aw_a
=-\frac1{4m^2}\sum_{a,b}
\operatorname{tr}\left((\nabla_aF_{ab})\Omega_b+F_{ab}\Omega_{ab}\right).
\tag{5}
$$
Only transverse $a$ contributes. The derivative is covariant in the actual Kato normal frame; a radial normal gauge may be used at the point.

There are two kinds of surviving term. First let $a=(i,c)$ be transverse and $b=(e,d)$ longitudinal. The true normal-shape derivative is $Y'_e[a]=JK_cY_i/m$. It gives
$$
\nabla_aF_{a,ed}
=\frac3{m^3}\operatorname{sym}(K_c^{\mathsf T}K_dJK_c)
\quad\text{in normal spatial block }i.
\tag{6}
$$
The other factor is (4).

Second, when both $a=(i,c)$ and $b=(j,d)$ are transverse, use the actual magnetic Hessian
$$
M=T^{\mathsf T}(S\delta_{rs}-2[K_r,K_s])T,\qquad \Omega=M^{1/2}.
$$
Its first transverse jet vanishes. The second jet therefore gives
$$
\begin{cases}
(\Omega_{ab})_{rr}=-\{K_c,K_d\}/(2m),&i=j,\ \text{every normal spatial }r,\\
(\Omega_{ab})_{ij}=-[K_c,K_d]/m,\quad
(\Omega_{ab})_{ji}=[K_c,K_d]/m,&i\ne j.
\end{cases}
\tag{7}
$$
The second line is essential; dropping the magnetic Hessian would remove most of the divergence. The Kato-frame terms at this order cancel by isometry against the constant scalar normal Hessian. The first Hessian is spatially diagonal, so its pairing with a first normal-frame jet also vanishes.

## Exact contraction

The new [exact script](binary-metric-compression-divergence.py) forms the actual four-color matrices and contracts (6)–(7). Equivalently, their needed complete color sums are
$$
\sum_{c,d}\operatorname{tr}(K_cK_dK_cK_d)=24,\qquad
\sum_{c,d}\operatorname{tr}(K_c^2K_d^2)=36.
\tag{8}
$$
The resulting traces in (5), before its $-1/(4m^2)$ factor, are:

| Source | Trace for one spatial class, in units $m^{-3}$ | Multiplicity | Contribution to $\operatorname{div}w$, in units $m^{-5}$ |
| --- | ---: | ---: | ---: |
| Normal-shape derivative (6) | $-72$ | $8$ | $144$ |
| Same-transverse frequency derivative | $90$ | $8$ | $-180$ |
| Unequal-transverse magnetic derivative | $36$ | $8\cdot7$ | $-504$ |

The [structured output](binary-metric-compression-divergence.json) records all sixteen color-pair traces in each class. Thus
$$
\boxed{
\operatorname{div}w=-\frac{540}{m^5},\qquad
-\frac12\operatorname{div}w=\frac{270}{m^5}I.
}
\tag{9}
$$
This is a new source calculation. The earlier positive quadratic-form term is not rerun.

## Density first jet and placement

The leading scalar density operator is fiberconstant in a neighborhood, not merely at the scalar point. After the normal connection is assigned to $\nabla$, its order-$m^{-2}$ part has the form $S_0(b)I$: the fast Laplacian of the quadratic normal-density jet and the purely base-density terms contain no remaining normal coordinate. The normal-connection matrix is traceless, and it supplies no extra leading fast differential operator. Terms still quadratic in $Y$ begin at coefficient order $Y^2/m^4$, whose Gaussian compression is order $m^{-5}$. Therefore
$$
\boxed{Q\,(\partial_aS_0)P=0.}
\tag{10}
$$
In particular the value $S_0=-24/m^2$ may be used in the frozen return without an omitted first-jet complement source in the ordinary Born–Huang graph. A center derivative changes its scalar value; a child first derivative vanishes at the scalar point by color invariance.

The previously specified direct density, next gauge, bare metric quadratic form and mixed gauge/Yukawa terms sum to $264/m^5$. Adding (9) gives $534/m^5$ for those direct entries before the separate slow Weyl lower term. This is still not the full $c_0$: frozen and complementary returns, ordinary static-section derivatives and the canonical normalization comparison remain in their assigned slots. Equation (9) closes only the real metric-compression divergence and must be counted once in the full operator assembly.
