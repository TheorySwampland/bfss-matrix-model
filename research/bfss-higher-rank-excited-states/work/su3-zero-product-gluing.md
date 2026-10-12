# SU(3) zero product and gluing

Date: 2026-10-12. Status: a zero-uniform resolvent theorem for a complete decoupled proper product, with the physical total position weight, and an explicit obstruction to making the usual angular resolvent-parametrix error small merely by moving the interface outward. The product theorem allows any nonnegative child and retains its entire point and continuous spectrum. It does not construct an actual SU(3) exterior inverse or prove a zero-uniform SU(3) limiting absorption principle. These deductions await independent review.

The unit entry, the current result in [research status](../STATUS.md), and [batch 019](../output/batch-019.md) were read. The completed low-positive-energy SU(3) LAP is an input with its stated nonuniformity at zero. The free input below is the all-angular estimate in [SU(2) zero free resolvent](su2-zero-free-resolvent.md); the actual local interaction estimate is in [continuous source map](su3-continuous-source-map.md).

## Product theorem

Let $h\ge0$ be any self-adjoint operator on a child Hilbert space $\mathcal H_B$, and let

$$
T_y=-\tfrac12\Delta_y,\qquad y\in\mathbb R^9,\qquad
K=h\otimes1+1\otimes T_y.
\tag{1}
$$

For the physical application, $\mathcal H_B$ is the internal physical SU(2) space, $h=H_2$, and $B$ denotes its matrix coordinate. Define

$$
r_y=\langle y\rangle,\qquad
\sigma=(1+|B|^2+|y|^2)^{1/2},\qquad W_s=\sigma^{-s}.
\tag{2}
$$

No commutation between $h$ and the child position multiplier is assumed. More generally, the conclusion applies to any positive multiplication weight satisfying $\sigma\ge r_y$.

For every $s>1$ and sufficiently small fixed $\epsilon>0$,

$$
\boxed{
\sup_{\substack{|z|<\epsilon\\\operatorname{Im}z\ne0}}
\|W_s(K-z)^{-1}W_s\|<\infty.
}
\tag{3}
$$

There is a bounded operator $G_{K,s}(0)$ such that

$$
\boxed{
\lim_{\substack{z\to0\\\operatorname{Im}z\ne0}}
\|W_s(K-z)^{-1}W_s-G_{K,s}(0)\|=0.
}
\tag{4}
$$

The limit has no restriction on the approach angle and is the same from both half-planes. Constants do not depend on the spectral multiplicity of $h$, its ground-state multiplicity, or a gap above any child eigenvalue. In particular, no child point projection is removed in (3).

### Free input

Write

$$
\mathcal R_s(w)=r_y^{-s}(T_y-w)^{-1}r_y^{-s}.
\tag{5}
$$

The radial multiplier in the free-resolvent note also applies on the full space. After the radial unitary, its angular operator is $-\Delta_{S^8}+12$. The inner boundary term vanishes at the regular origin, instead of contributing the favorable exterior Dirichlet term. It gives the critical estimate with $|y|^{-1}$ weights; $r_y^{-s}\le |y|^{-1}$ for $s\ge1$ then gives

$$
\sup_{w\notin[0,\infty)}\|\mathcal R_s(w)\|\le C_s,
\qquad s\ge1.
\tag{6}
$$

The same compact-source and tail argument used in that note proves norm continuity at zero on the full space for $1<s<5/2$. The compact region now includes the origin, where the ordinary free elliptic estimate applies. For larger $s$, sandwich the result for a fixed exponent in $(1,5/2)$ by the additional bounded position multipliers. Consequently, for every $s>1$, there is a bounded $\mathcal R_s(0)$ and a modulus $\omega_s(a)\to0$ such that

$$
\sup_{\substack{|w|\le a\\w\notin[0,\infty)}}
\|\mathcal R_s(w)-\mathcal R_s(0)\|\le\omega_s(a).
\tag{7}
$$

At negative real $w$, the usual resolvent is meant. The zero operator in (7) is the weighted free Green operator, not an unweighted inverse on $L^2$.

### Spectral integral

Since the outer weight commutes with the child spectral measure, the spectral theorem gives

$$
r_y^{-s}(K-z)^{-1}r_y^{-s}
=\int_{[0,\infty)}^{\oplus}\mathcal R_s(z-t)\,dE_h(t).
\tag{8}
$$

Equation (6) bounds this operator uniformly. Its candidate zero limit is the bounded direct integral of $\mathcal R_s(-t)$, with the value $\mathcal R_s(0)$ at $t=0$.

To prove norm convergence, fix $\delta>0$. For $0\le t\le\delta$, (7) gives

$$
\|\mathcal R_s(z-t)-\mathcal R_s(-t)\|
\le\omega_s(|z|+\delta)+\omega_s(\delta).
\tag{9}
$$

For $t\ge\delta$ and $|z|<\delta/2$, the unweighted resolvent identity and $\|r_y^{-s}\|\le1$ give

$$
\|\mathcal R_s(z-t)-\mathcal R_s(-t)\|
\le\frac{|z|}{(t-|z|)t}
\le\frac{2|z|}{\delta^2}.
\tag{10}
$$

First choose $\delta$ small in (9), then let $z\to0$ in (10). The essential supremum over the complete child spectral measure tends to zero. This proves the outer-weighted norm limit without any child spectral gap.

Finally put

$$
M_s=(r_y/\sigma)^s,\qquad \|M_s\|\le1.
\tag{11}
$$

These are physical position multipliers, and

$$
W_s(K-z)^{-1}W_s
=M_s\bigl[r_y^{-s}(K-z)^{-1}r_y^{-s}\bigr]M_s.
\tag{12}
$$

No multiplier is commuted through the resolvent in (12). Equations (3)--(4) follow. This proves the total physical weight comparison without identifying physical child position with free scattering position.

### Child spectrum

For the actual child $h=H_2$, the zero eigenspace contributes exactly

$$
\Pi_{02}\otimes(T_y-z)^{-1}
\tag{13}
$$

before the physical weights are applied. The continuous child and every positive child atom are included in the same integral (8). The known positive child point-energy gap can provide a separate bound on the positive atomic contribution near zero, but is unnecessary for this theorem. The actual [SU(2) reduced zero resolvent](su2-zero-resolvent.md) is a stronger internal-position input for other purposes; it is not needed to prove (3).

The regular three-singleton model is the free eighteen-dimensional Cartan Hamiltonian. Its corresponding zero-uniform total-radius estimate follows from the same radial argument; the angular lower bound is stronger in that dimension.

## Actual local interaction

The unrestricted annular Schur comparison in [continuous source map](su3-continuous-source-map.md#local-graph-without-angular-coercivity) gives, on an interior-supported proper-channel test,

$$
\left|\mathfrak f_{E,R}[f]-q_K[f]+E\|f\|^2\right|
\le C\left(
R^{-3}q_K[f]
+R^{-5/2}q_K[f]^{1/2}\|f\|
+R^{-3}\|f\|^2
\right).
\tag{14}
$$

The constants are controlled by a fixed energy ceiling. This uses the full physical internal Hamiltonian; it does not replace its form by ordinary internal kinetic energy. In particular, (14) has a bound by $CR^{-5/2}(q_K[f]+\|f\|^2)$.

This is a suitable local interaction order for a zero-energy construction. In the SU(2) exterior proof, an actual global remainder with this order gives a weighted form norm $CR^{2s-5/2}$, and the free exterior inverse has norm $CR^{2-2s}$. Their product is $CR^{-1/2}$ for $1<s<5/4$. For SU(3), (14) alone does not supply such a global remainder: its proper-channel tube has an internal conic boundary, and the complement of one proper channel contains other open regular configurations. The local complementary gap is therefore not a growing gap on that entire global complement.

## Critical angular error

Let $\theta_a$ be a smooth squared angular partition and $G_a(z)=(K_a-z)^{-1}$ a model inverse. A localized inverse assembled in the form $\sum_a\theta_aG_a(z)\theta_a$ produces the retained transport

$$
\mathcal E_{\rm ang}(z)
=\sum_a[K_a,\theta_a]G_a(z)\theta_a,
\tag{15}
$$

with the actual identifications on either side in the physical construction. The leading coefficients in $[K_a,\theta_a]$ have sizes $r^{-1}\partial$ and $r^{-2}$. They are critical for the zero-energy inverse. The identity $\sum_a\theta_a\,d\theta_a=0$ does not cancel (15), because the inverse remains between the cutoff factors.

This failure of smallness occurs already for identical free charts. Let $K_R=-\Delta_D/2$ on $\Omega_R=\{x\in\mathbb R^9:|x|>R\}$. Choose a nonconstant smooth real function $\alpha$ on $S^8$, with range in a small interval, and put

$$
\theta_1(x)=\cos\alpha(x/|x|),\qquad
\theta_2(x)=\sin\alpha(x/|x|).
\tag{16}
$$

Thus $\theta_1^2+\theta_2^2=1$. For $z\notin[0,\infty)$ define

$$
P_R(z)=\sum_{j=1}^2\theta_j(K_R-z)^{-1}\theta_j,
\qquad
E_R(z)=(K_R-z)P_R(z)-1
=\sum_{j=1}^2[K_R,\theta_j](K_R-z)^{-1}\theta_j.
\tag{17}
$$

All the displayed error operators are bounded on $L^2$ at negative energy. Let $U_R:L^2(\Omega_1)\to L^2(\Omega_R)$ be the unitary dilation. Since the partition is homogeneous of degree zero,

$$
K_R=R^{-2}U_RK_1U_R^*,\qquad
\boxed{\ E_R(-R^{-2})=U_RE_1(-1)U_R^*.\ }
\tag{18}
$$

The operator $E_1(-1)$ is nonzero. The negative Dirichlet free Green kernel is strictly positive in the connected exterior by the maximum principle. The kernel of $P_1(-1)$ is that Green kernel multiplied by

$$
\sum_{j=1}^2\theta_j(x)\theta_j(x')
=\cos\bigl(\alpha(x/|x|)-\alpha(x'/|x'|)\bigr).
\tag{19}
$$

This factor differs from one on an open set. Hence $P_1(-1)\ne(K_1+1)^{-1}$, which proves $E_1(-1)\ne0$. Consequently

$$
\|E_R(-R^{-2})\|=\|E_1(-1)\|>0
\tag{20}
$$

for every $R$. Polynomial input and output weights of the same exponent do not change this dilation obstruction: their factors $R^{\pm s}$ cancel. The negative-energy example already excludes a tail estimate tending to zero uniformly in a zero-energy disk for this parametrix error. It does not obstruct the free inverse itself, which is exactly known.

The actual charge analogue is the leading retained angular term in [homogeneous extraction](su3-homogeneous-extraction.md#bulk-and-angular-cutoff), equations (13)--(14). Its scale is critical on genuine regular-valley form vectors as well. Batch 019 cancels the appropriate signed contribution in a weak-current calculation. That result is not a resolvent identity cancelling (15).

## Remaining gluing theorem

The model estimates and local interaction order isolate a concrete missing construction: an actual matched all-channel exterior inverse, or an equivalent resolvent parametrix, which incorporates the critical retained angular transport into its leading operator. Its remaining error must have a uniformly small weighted norm, for example $CR^{-\varepsilon}$ with $\varepsilon>0$, and its inverse must be norm-continuous at zero. A global complementary inverse and the nonlocal complex-energy Schur family must belong to that same construction; separate annular minimizers are insufficient.

Once such an exterior inverse is available, the compact-core zero step has established inputs. The [all-rank zero Green theorem](all-rank-zero-green.md) identifies every sufficiently mildly weighted physical zero solution with an actual ground state and supplies the sourced square-integrability statement. It also gives finite-dimensionality and the moments needed for the shift $H_3+\mu\Pi_{03}$. The physical compact-boundary Fredholm argument can then use that shift to make its zero kernel trivial and extend the inverse through a small complex neighborhood. Those facts do not themselves remove the critical exterior error (15).

The conclusion proved here is therefore the full decoupled product estimate (3)--(4), together with the exact scale obstruction (18)--(20) for a naive angular inverse assembly. No zero-uniform physical SU(3) resolvent estimate is claimed.
