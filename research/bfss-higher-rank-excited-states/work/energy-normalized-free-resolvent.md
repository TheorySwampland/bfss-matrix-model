# Energy-normalized free resolvent

Date: 2026-10-20. Batch: 061. Status: a uniform exterior Dirichlet graph inverse with both derivative slots normalized by the energy scale. The estimate includes the form-source contact term and every angular mode. The unit [entry](../ENTRY.md) was read in full. These deductions await independent review.

## Space and result

Let $T_R=-\Delta_D/2$ on the spherical exterior $\Omega_R=\{x\in\mathbb R^d:|x|>R\}$, where $d\ge3$. A complete independent Hilbert fiber is allowed. Fix $s>1$, $L\ge1$, and $R\ge1$. Write $r=|x|$ and define

$$
\|u\|_{X_{-s,L}}^2
=\|r^{-s}u\|^2
+L^{-1}\|r^{-s}\nabla u\|^2,
\qquad
Y_{s,L}=(X_{-s,L})^*.
\tag{1}
$$

The graph space is the weighted completion of the Dirichlet form core, and the dual uses the unweighted physical pairing. The minus sign in the source dual is essential: $Y_{s,L}$ is not $(X_{s,L})^*$.

For every fixed $C_0$, one has

$$
\boxed{
\|(T_R-\zeta)^{-1}\|_{Y_{s,L}\to X_{-s,L}}
\le C_{s,C_0}R^{2-2s},
\qquad
\operatorname{Im}\zeta\ne0,\quad
\operatorname{Re}\zeta\le C_0L.
}
\tag{2}
$$

There is no constant depending on $L$, $R$, an angular degree, or the fiber dimension. In particular (2) covers $R\ge L$, $s=9/8$, and every shift $|\zeta|\le C_0L$. The larger half-plane range in (2) also includes arbitrarily negative closed-channel shifts.

The source representation corresponding to (1) is

$$
g=g_0-L^{-1/2}\operatorname{div}g_1,
\qquad
\|r^sg_0\|^2+\|r^sg_1\|^2
\le C\|g\|_{Y_{s,L}}^2,
\tag{3}
$$

with an infimum over representations. Here $g_1$ is a complete vector-valued source. Formula (3) follows by applying Hilbert-space duality to the isometric map
$u\mapsto(r^{-s}u,L^{-1/2}r^{-s}\nabla u)$.

## Hilbert source

The critical exterior theorem in [exterior Dirichlet current](exterior-dirichlet-current.md) gives

$$
\sup_{\operatorname{Im}\zeta\ne0}
\|r^{-1}(T_R-\zeta)^{-1}r^{-1}\|
\le C_d.
\tag{4}
$$

Since $r\ge R$, multiplication by $r^{1-s}$ gives

$$
\|(T_R-\zeta)^{-1}\|_{L^2_s\to L^2_{-s}}
\le \kappa,\qquad
\kappa=C_{d,s}R^{2-2s}.
\tag{5}
$$

Put $u=(T_R-\zeta)^{-1}g$, initially for a Hilbert source. Testing the equation against $r^{-2s}u$ and taking its real part gives the weighted Dirichlet estimate

$$
\|r^{-s}\nabla u\|^2
\le C_s\bigl((\operatorname{Re}\zeta)_++R^{-2}\bigr)
\|r^{-s}u\|^2
+C_s|\langle r^{-2s}u,g\rangle|.
\tag{6}
$$

The boundary term at $r=R$ vanishes because the form trace is zero. A further outer cutoff and form approximation justify the identity; derivatives of the weight cost at most $C_sR^{-1}$. No angular derivative is discarded.

For $g\in L^2_s$, set $F=\|r^sg\|$ and $U=\|r^{-s}u\|$. Then

$$
|\langle r^{-2s}u,g\rangle|
\le R^{-2s}UF,\qquad U\le\kappa F.
\tag{7}
$$

After division by $L$, equations (6)--(7) imply

$$
L^{-1}\|r^{-s}\nabla u\|^2
\le C\bigl(\kappa^2+L^{-1}R^{-2s}\kappa\bigr)F^2
\le C\kappa^2F^2.
\tag{8}
$$

The last step uses
$L^{-1}R^{-2s}/R^{2-2s}=1/(LR^2)\le1$.
Thus the inverse maps $L^2_s$ to $X_{-s,L}$ with norm $C\kappa$.

## Complete form source

Applying the preceding estimate to the adjoint resolvent and taking duals gives

$$
\|(T_R-\zeta)^{-1}\|_{Y_{s,L}\to L^2_{-s}}
\le C\kappa.
\tag{9}
$$

It remains to control the derivative output for a source (3). Put
$F^2=\|r^sg_0\|^2+\|r^sg_1\|^2$ and
$P=\|r^{-s}\nabla u\|$.
The source term in (6) is bounded by

$$
C_sR^{-2s}FU
+C_sL^{-1/2}R^{-2s}F(P+R^{-1}U).
\tag{10}
$$

This follows by pairing $g_1$ with the full gradient of $r^{-2s}u$, including its differentiated weight. It is the contact term that would be missed by lifting only the two external Hilbert weights.

Let $D=L^{-1/2}P$ and $\alpha=L^{-1}R^{-2s}$. Combining (6), (10), and $\operatorname{Re}\zeta\le C_0L$ gives

$$
D^2\le C U^2+C\alpha F(U+D).
\tag{11}
$$

Young's inequality absorbs the term linear in $D$. Consequently

$$
D\le C(U+\alpha F)
\le C(\kappa+\alpha)F
\le C\kappa F.
\tag{12}
$$

Equation (9) supplied the middle inequality. Taking the infimum in (3) proves (2). The argument first applies on a dense form-source core and then defines its unique bounded extension.

Both derivative slots are needed for this normalization. The remaining contact coefficient is exactly $L^{-1}R^{-2s}$, and its ratio to the desired inverse scale is $1/(LR^2)$. It therefore causes no additional energy loss.

## Complete spectral fiber

If an independent child energy $e\ge0$ is resolved spectrally, take $\zeta=z-e$ in (2). The upper bound $\operatorname{Re}(z-e)\le C_0L$ holds whenever $\operatorname{Re}z\le C_0L$, regardless of how large $e$ is. The constants are uniform, so direct integration preserves (2), with the complete child spectrum retained and the outer derivative graph in (1).

The same estimate holds if both graph weights use any total radius $\rho\ge r$. Indeed,

$$
\|u\|_{X_{-s,L}(\rho)}
\le \|u\|_{X_{-s,L}(r)},\qquad
Y_{s,L}(\rho)\hookrightarrow Y_{s,L}(r)
\tag{13}
$$

with inclusion norm at most one. Composing these two inclusions with (2) proves the assertion. The total radius may depend on the child variable and need not commute with the child spectral resolution; the comparison takes place after the fiber estimate. The derivative in both graph norms remains the outer derivative.

The child form graph can also be included, with the same energy normalization. Let $h\ge0$ be any independent self-adjoint child operator and put $K_R=h+T_R$. Define

$$
\|u\|_{\mathbb X_{-s,L}}^2
=\|r^{-s}u\|^2
+L^{-1}\left(
\|r^{-s}\nabla u\|^2+\|r^{-s}h^{1/2}u\|^2
\right),
\qquad
\mathbb Y_{s,L}=(\mathbb X_{-s,L})^*.
\tag{14}
$$

Then

$$
\boxed{
\|(K_R-z)^{-1}\|_{\mathbb Y_{s,L}\to\mathbb X_{-s,L}}
\le C_{s,C_0}R^{2-2s},
\qquad \operatorname{Im}z\ne0,\quad
\operatorname{Re}z\le C_0L.
}
\tag{15}
$$

The direct integral already supplies the Hilbert weighted estimate (5). In the real weighted identity, the independent positive child adds $\|r^{-s}h^{1/2}u\|^2$ to the left side of (6), because $r$ commutes with $h$. Thus (8) holds for both graph outputs. Duality again proves (9), now with $\mathbb Y$ as source.

The complete dual source is

$$
g=g_0-L^{-1/2}\operatorname{div}g_1
+L^{-1/2}h^{1/2}g_2,\qquad
\sum_{j=0}^2\|r^sg_j\|^2
\le C\|g\|_{\mathbb Y_{s,L}}^2.
\tag{16}
$$

The added source pairing is bounded by
$L^{-1/2}R^{-2s}F\|r^{-s}h^{1/2}u\|$.
Consequently (11)--(12) hold with
$D=L^{-1/2}(\|r^{-s}\nabla u\|^2+\|r^{-s}h^{1/2}u\|^2)^{1/2}$.
This proves (15) with precisely the same contact coefficient. The total-radius inclusion (13) applies to this enlarged graph as well, provided the weighted child term means $\|\rho^{-s}h^{1/2}u\|$ in that order.

The theorem supplies the exterior inverse estimate, including the normalized child form graph. It does not identify a physical BFSS complementary domain with this exterior product. That identification and the actual weighted perturbation estimate belong to the physical construction using this lemma.
