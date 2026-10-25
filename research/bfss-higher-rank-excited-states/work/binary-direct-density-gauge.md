# Binary direct density and gauge coefficient

Date: 2026-10-25. Batch: 100. The [entry](../ENTRY.md) was read in full. This note computes the direct half-density potential and the next inverse-orbit gauge-square coefficient at the scalar binary base. Their order-five scalar sum is $648/m^5$. The order-two scalar density operator is exactly $-24I/m^2$ on the fast complement as well as on the vacuum.

These are specified direct terms in the [constant-scalar inventory](binary-fifth-order-scalar-source.md). They exclude the action of the slow metric on the base-dependent fast section, its graph, and the mixed gauge-momentum operator. Those sources are separate and must be counted once when the differential graph is assembled.

## Exact block identity

Use the real trace metric, canonical center coordinate $C$, $m=\kappa|C|$ with $\kappa=\sqrt{3/2}$, and the actual Kato-normal coordinate $Y$. Write $A=\mathcal A_0$, $K=A^*A$ and $S=L^*L$. In the binary chart the real bracket gives
$$
(dL[p])^*Y=-A^*p,\qquad
C_\ell=S^{-1/2}A^*,\qquad
\mathsf H=S^{-1/2}(S-K).
\tag{1}
$$
Consequently the [exact density and inverse differential](su3-explicit-binary-normal-geometry.md#exact-differential-and-density) imply
$$
j=\frac{\det(S-K)}{\sqrt{\det S}},\qquad
\ell:=\log j=\frac12\operatorname{tr}\log S
-\operatorname{tr}(S^{-1}K)
-\frac12\operatorname{tr}(S^{-1}K)^2+\cdots .
\tag{2}
$$
All determinants and traces in (2) are on the four real off-block colors.

At $B=0$, choose the center direction $e$. Then $S=m^2I$, $Y_e=0$ and a local parallel normal frame has $C_t=0$. Put $D=AA^*/m^2$ and $Q=K/m^2$. In this frame the exact relevant metric blocks are
$$
G_{bb}=(I+D)(I-D)^{-2},\qquad
G_{\eta\eta}=\frac1{m^2}(I+Q)(I-Q)^{-2},\qquad
G_{yy}=I.
\tag{3}
$$
Here $\eta$ is the unscaled coarse covector. In particular,
$$
G_{bb}=I+\frac3{m^2}AA^*+O(Y^4/m^4),\qquad
G_{\eta\eta}=\frac1{m^2}I+\frac3{m^4}K+O(Y^4/m^6).
\tag{4}
$$
A radial gauge for the normal connection has both $C_t=0$ and $\sum_a\partial_a(C_t)_a=0$ at the chosen point. Thus its mixed divergence does not supply an extra density term there. This is a frame choice for evaluating a scalar invariant, not deletion of the connection: covariant base derivatives of $Y$ are retained below. The invariant coarse divergence vanishes on the density. The binary off-block complement is a symmetric-space direction, so the local invariant orbital frame has no additional trace-of-structure-constant divergence.

## Base derivative

Let $K_c=\operatorname{ad}_{\mathbb R}(q_c)|_{\mathfrak f}$ for the three trace-orthonormal child colors and the canonical center color, and let $J=K_E/\kappa$. The actual four-color matrices obey
$$
J^2=-I,\qquad
\sum_{c=1}^3K_c^2=-\frac32I,\qquad
\sum_{c=1}^3K_c^2+K_E^2=-3I.
\tag{5}
$$
Only longitudinal base variations have a nonzero first derivative of $S$. At the scalar base,
$$
\sum_a(S'_a)^2=12m^2I,\qquad
\Delta_bS=54I,\qquad
\Delta_bS^{-1}=-\frac{30}{m^4}I.
\tag{6}
$$
The sum runs over all twenty-seven child and nine canonical-center coordinates.

Put $\ell_0=\frac12\operatorname{tr}\log S$. Its Hessian, in units $m^{-2}$, is $-2$ in each longitudinal child direction and $+2$ in each transverse child direction; the corresponding center entries are $-6$ and $+6$. Hence
$$
\Delta_b\ell_0=\frac{84}{m^2},\qquad
|d_b\ell_0|^2=\frac{24}{m^2},\qquad
d_b\ell_0=\frac{4\kappa}{m}\,dC_e.
\tag{7}
$$

For $\ell_2=-\operatorname{tr}(S^{-1}K)$, the first normal-frame variation of $Y$ is entirely longitudinal:
$$
Y'_e[p]=\frac1mJA^*p,\qquad Y'_\alpha[p]=0\quad(\alpha\perp e).
\tag{8}
$$
Thus $K'_p=0$ at the scalar point. Moreover $\operatorname{tr}K=3|Y|^2$ and the Kato identification is an isometry, so $\Delta_b\operatorname{tr}K=0$. Equations (6)–(8) give
$$
\Delta_b\ell_2=\frac{90}{m^4}|Y|^2.
\tag{9}
$$

The correction to the slow divergence is not zero merely because $AA^*d\ell_0=0$ at the point. Differentiate before evaluating. In a transverse child direction,
$$
\partial_p(A^*d\ell_0)
=-\frac4{m^2}A^*p,
$$
whereas the derivative is zero in a transverse center direction. The first contribution is $-6A^*p/m^2$ from the changing normal vector in (8), and the Hessian in (7) adds $2A^*p/m^2$ for child directions or $6A^*p/m^2$ for center directions. Using (5),
$$
\operatorname{div}_b\left(\frac3{m^2}AA^*d_b\ell_0\right)
=-\frac{18}{m^4}|Y|^2,\qquad
2\,d_b\ell_0\cdot d_b\ell_2=\frac{72}{m^4}|Y|^2.
\tag{10}
$$
The term $(d\ell_0)^*(3AA^*/m^2)d\ell_0$ is zero.

## Full density potential

The exact [half-density operator](binary-physical-kinetic-source.md#density-and-divergence) has
$$
V_j=\frac14\operatorname{div}_{\nu}(G\,d\ell)
+\frac18|d\ell|_G^2.
\tag{11}
$$
At order two the fast Laplacian of $\ell_2=-3|Y|^2/m^2$ gives $-48/m^2$, while (7) contributes $21/m^2+3/m^2$. Therefore the actual order-two scalar operator is
$$
\boxed{S_{\mathrm{density}}=-\frac{24}{m^2}I.}
\tag{12}
$$
It has no fast-coordinate or fast-derivative dependence at this order. In the frozen normalized return this constant shifts the central word by $(-24)PW^2P/4=-1152I$ and the fold by $-(-24)M_2=+1152I$. Its fourth-return increment is consequently zero. It must not be represented as a new independent complement excitation.

For the next term, the bare Gaussian has covariance $I/(2m)$ on thirty-two real coordinates. The accepted one-spatial-vector color identity is $\operatorname{tr}K(Y)^2=9|Y|^4/2$. Eight independent spatial vectors then give
$$
\mathbb E|Y|^2=\frac{16}{m},\qquad
\mathbb E\operatorname{tr}K^2=\frac{720}{m^2},\qquad
\mathbb E\Delta_Y\operatorname{tr}K^2=\frac{5760}{m}.
\tag{13}
$$
The last identity follows from Gaussian integration and homogeneity of the quartic polynomial.

The fast part of (11) is therefore
$$
-\frac1{8m^4}\mathbb E\Delta_Y\operatorname{tr}K^2
+\frac9{2m^4}\mathbb E|Y|^2
=-\frac{648}{m^5}.
\tag{14}
$$
The slow part, including the metric divergence (10), is
$$
\frac1{m^4}\left[\frac{90-18}{4}+\frac{72}{8}\right]\mathbb E|Y|^2
=\frac{432}{m^5}.
\tag{15}
$$
Combining them proves the full direct density compression
$$
\boxed{\langle V_j\rangle_0
=-\frac{24}{m^2}-\frac{216}{m^5}+O(m^{-8}).}
\tag{16}
$$
The displayed remainder concerns this direct scalar-base Gaussian compression, not the complete effective Hamiltonian.

## Next gauge square

Physical equivariance replaces the off-block coarse derivative by its full fermionic generator $g_a$. The leading scalar expectation $\langle\sum_ag_a^2/2\rangle_0=24$ is an accepted input; invariant color covariance gives $\langle g_ag_b\rangle_{\mathrm{Cl}\,0}=12\delta_{ab}$. Meanwhile the Gaussian color contraction gives $\mathbb E K=12I/m$. Thus the next term in (4) supplies
$$
\boxed{
\left[\frac3{2m^4}\sum_{a,b}\langle K_{ab}g_ag_b\rangle_0\right]_{\mathrm{Cl}\,0}
=\frac{864}{m^5}.
}
\tag{17}
$$
This term is the direct next inverse-orbit coefficient. It is separate from the leading gauge square inside the frozen return and from the mixed gauge-momentum metric.

The allocated direct density-plus-gauge scalar is therefore
$$
\boxed{\frac{-216+864}{m^5}=\frac{648}{m^5}.}
\tag{18}
$$

The [new exact script](binary-direct-density-gauge.py) checks the actual color identities, all base Hessian entries, the inverse-Gram Laplacian and the resulting direct contractions. Its [structured output](binary-direct-density-gauge.json) records the accepted inputs separately. No previous coefficient script is executed.

The complete $c_0$ additionally needs the frozen scalar return, the ordinary and complementary derivative graphs, the metric acting on their sections, the mixed gauge-momentum source, and the ordered lower terms. Equation (18) supplies the specified direct geometric entries only. No sign or spectral conclusion is inferred from this subtotal.
