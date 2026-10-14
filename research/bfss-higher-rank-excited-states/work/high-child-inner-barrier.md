# High-child inner barrier

Date: 2026-10-14. Batch: 043. Status: a uniform inner forbidden-region estimate for genuine high-first-row SU(2) child eigenfunctions, and a consequence for direct projections of compact sources. The new derivation awaits independent review. The unit [ENTRY](../ENTRY.md) was read in full. This does not estimate the full interacting SU(3) outgoing response.

The [signed child mesh](signed-child-threshold-mesh.md) places genuine admitted child energies near every high parent energy. Their full background resolvent makes the circular norm test fail in [the norm obstruction](core-resolvent-norm-obstruction.md). The estimate below concerns a different object: the overlap of those actual child eigenvectors with the compact source region. It does not replace an interacting eigenvector by its finite-occupation trial.

## Result

Fix lower rows $\mu'=(u,v,d)$ and an energy constant $C_0>0$. Let $\Pi_{a,e}$ be the complete physical SU(2) eigenprojection at energy $e$ and ordinary type

$$
\mu_a=(a,u,v,d),\qquad 0\le e\le C_0a^{2/3}.
\tag{1}
$$

If the eigenspace is absent, the projection is zero. Let $r=|B|$ be the full Euclidean radius of the 27 child coordinates. There are constants $\varepsilon>0$, $a_0$ and $C$, independent of the eigenvalue and its multiplicity, such that, for

$$
b_a=\varepsilon a^{2/3},\qquad a\ge a_0,\qquad 0<r_0<b_a/2,
$$

one has

$$
\boxed{
\|\mathbf1_{\{r\le r_0\}}\Pi_{a,e}\|
=\|\Pi_{a,e}\mathbf1_{\{r\le r_0\}}\|
\le \frac C a\left(\frac{2r_0}{b_a}\right)^{a/4}.
}
\tag{2}
$$

The estimate retains the entire child Clifford module and every eigenvector in the stated eigenspace. It uses the ambient angular action, so neither a principal-axis slice nor a collision cutoff is involved.

For a high parent energy $E$, the mesh families have $a\asymp E^{3/2}$. At the compact physical core radius $r_0=C_*E^{1/4}$, (2) gives

$$
\boxed{
\|\mathbf1_{\{r\le C_*E^{1/4}\}}\Pi_{a,e}\|
\le C\exp[-cE^{3/2}\log E].
}
\tag{3}
$$

The same estimate holds for the orthogonal direct sum of any chosen one-energy-per-type mesh projections in a fixed window $c_1E^{3/2}\le a\le c_2E^{3/2}$. No multiplicity or channel-count factor is required.

## Ambient angular bound

Use the actual child Hamiltonian in the prescribed normalization,

$$
H_2=\frac12(-\Delta_B)+V_4(B)+V_F(B),
\qquad V_4\ge0,\quad \|V_F(B)\|\le C_Fr.
\tag{4}
$$

The finite constant $C_F$ concerns the full $2^{24}$-dimensional Clifford fiber. Write $J_{ij}=L_{ij}+S_{ij}$ for the total spatial generator, its orbital part and its finite fermion part. With the usual orthonormal angular basis,

$$
C_9(\mu_a)=a(a+7)+u(u+5)+v(v+3)+d(d+1),
\qquad
s_F^2=\left\|\sum_{i<j}S_{ij}^2\right\|<\infty.
\tag{5}
$$

For every vector $w$ in this ordinary isotype, the triangle inequality in the direct sum over $i<j$ gives

$$
\left(\sum_{i<j}\|L_{ij}w\|^2\right)^{1/2}
\ge\left(\sqrt{C_9(\mu_a)}-s_F\right)\|w\|.
\tag{6}
$$

Radial multipliers commute with all these generators. Consequently (6) also holds with the radial weight $r^{-1}$ inserted on both sides.

For clarity, the ambient orbital estimate is pointwise. Given a real antisymmetric spatial matrix $A$ with $\sum_{i<j}A_{ij}^2=1$, its operator norm is at most one, and hence $|AB|\le r$. Duality between $A$ and the orbital covector gives

$$
\sum_{i<j}|L_{ij}w(B)|^2\le r^2|\nabla_Bw(B)|^2.
\tag{7}
$$

For vector-valued $w$ the same inequality is applied to each fiber component and summed. Equivalently, the largest eigenvalue of the spatial orbit inertia is the sum of the two largest squared singular values of $B$, which is at most $r^2$. Combining (6) and (7) yields

$$
\frac12\|\nabla_Bw\|^2
\ge\frac12\left(\sqrt{C_9(\mu_a)}-s_F\right)^2
\|r^{-1}w\|^2.
\tag{8}
$$

Take $a_0$ large enough that the parenthesis is at least $a/2$. The actual form then satisfies

$$
q_2[w]-e\|w\|^2
\ge\int\left(\frac{a^2}{8r^2}-C_Fr-e\right)|w|^2\,dB.
\tag{9}
$$

The color singlet restriction is preserved by every radial multiplier used here. No angular momentum is assigned to a finite fast oscillator in (8): it is the complete spatial orbital angular momentum of the genuine eigenfunction.

## Forbidden ball

Choose $\varepsilon>0$ so small that

$$
C_F\varepsilon^3+C_0\varepsilon^2\le\frac1{16}.
\tag{10}
$$

For $r\le b_a=\varepsilon a^{2/3}$ and $e$ as in (1),

$$
(C_Fr+e)r^2\le(C_F\varepsilon^3+C_0\varepsilon^2)a^2.
$$

Thus every form vector of this type supported in the ball obeys

$$
\boxed{
q_2[w]-e\|w\|^2
\ge\frac{a^2}{16}\|r^{-1}w\|^2.
}
\tag{11}
$$

Only the nonnegative quartic term was discarded. In particular (11) includes all noncommuting child configurations in the ball and does not require proximity to a valley.

## Weighted eigenfunction identity

Let $\psi\in\operatorname{Ran}\Pi_{a,e}$ be normalized. Take a radial smooth $\chi_a$ equal to one on $r\le b_a/2$, zero on $r\ge b_a$, with $|\nabla\chi_a|\le C/b_a$. For $M>0$, set

$$
\Phi_M(r)=\frac a4\min\left\{\log_+\frac{b_a}{2r},M\right\}.
\tag{12}
$$

This bounded Lipschitz weight is constant near the origin and is zero on the support of $\nabla\chi_a$. Its derivative has magnitude at most $a/(4r)$. Lipschitz approximation, or the form product rule, justifies its use in the exact eigenfunction identity

$$
q_2[\chi_ae^{\Phi_M}\psi]
-e\|\chi_ae^{\Phi_M}\psi\|^2
=\frac12\int\bigl|\nabla(\chi_ae^{\Phi_M})\bigr|^2|\psi|^2\,dB.
\tag{13}
$$

The potential is matrix-valued but commutes with this scalar multiplier. The two multiplier derivatives have disjoint supports, so their cross term vanishes. Apply (11) to the left side and the derivative bounds to the right side. Absorbing the weight derivative gives

$$
\frac{a^2}{32}\int r^{-2}\chi_a^2e^{2\Phi_M}|\psi|^2\,dB
\le\frac C{b_a^2}\int_{b_a/2\le r\le b_a}|\psi|^2\,dB
\le\frac C{b_a^2}.
\tag{14}
$$

The constants do not depend on $M$. Since $r\le b_a$ on the cutoff support, monotone convergence gives

$$
\int\chi_a^2
\exp\!\left[\frac a2\log_+\frac{b_a}{2r}\right]|\psi|^2\,dB
\le\frac C{a^2}.
\tag{15}
$$

In particular, on $r\le r_0<b_a/2$ the weight is at least $(b_a/(2r_0))^{a/2}$. This proves (2) first for each normalized eigenvector, and then for the complete eigenspace because every linear combination at the same energy obeys the same identity. The equality of the two operator norms in (2) follows by taking adjoints.

No pointwise eigenfunction normalization, finite eigenvalue multiplicity estimate or fast-occupation purity enters the argument. The operator-domain eigenvector suffices; local elliptic regularity supplies the needed local form tests.

## Mesh projection at the core scale

For the signed mesh, choose the actual eigenvalue $e_a$ already supplied in each admitted parity type. Let $\mathcal A_E$ be any subset of

$$
c_1E^{3/2}\le a\le c_2E^{3/2},
\qquad 0<c_1<c_2<\infty,
$$

and put

$$
\mathsf P_E=\bigoplus_{a\in\mathcal A_E}\Pi_{a,e_a}.
\tag{16}
$$

The energy bound (1) holds with a fixed $C_0$ for either fixed-occupation mesh. Each summand has a different ordinary first row. The radial multiplication operator commutes with the ordinary isotypic projections, so

$$
\|\mathbf1_{\{r\le r_0\}}\mathsf P_E\|
=\sup_{a\in\mathcal A_E}
\|\mathbf1_{\{r\le r_0\}}\Pi_{a,e_a}\|.
\tag{17}
$$

This is why the number of mesh channels does not multiply the estimate.

At $r_0=C_*E^{1/4}$,

$$
\log\frac{b_a}{2r_0}
=\frac34\log E+O(1)
$$

uniformly in the stated range. Equations (2) and (17) prove

$$
\boxed{
\|\mathbf1_{\{r\le C_*E^{1/4}\}}\mathsf P_E\|
\le C\exp[-cE^{3/2}\log E].
}
\tag{18}
$$

The leading logarithm is expressed in parent energy: $a^{2/3}\asymp E$, while the compact core radius is $E^{1/4}$. It does not say that every child channel with energy below $E$ has this suppression. Low-first-row channels remain outside (16).

## Direct compact-source response

The Clifford Hilbert space of a fixed block decomposition factors into the child module and a finite complementary module. Tensor (18) with an arbitrary spectator Hilbert space. Every source $F_E(B,\xi)$ supported in $|B|\le C_*E^{1/4}$ satisfies

$$
\|(\mathsf P_E\otimes I)F_E\|
\le C\exp[-cE^{3/2}\log E]\|F_E\|.
\tag{19}
$$

In particular this applies to the compact physical core and its compact operator-coupling vectors when expressed in a fixed ambient block-coordinate decomposition. Their full configuration support implies the stated child-radius support. It also applies after any uniformly bounded fiberwise fast contraction that preserves that support. It is a statement about their direct child spectral projection, not a spectral projection of the full parent Hamiltonian.

For the actual self-adjoint decoupled channel

$$
K=H_2\otimes I+I\otimes T_C,
\qquad T_C\ge0,
$$

write $\widehat{\mathsf P}_E=\mathsf P_E\otimes I$ and let $\chi_E$ be any contraction multiplier supported in this child ball. The projection reduces $K$. The physical nonreal resolvent bound therefore gives

$$
\boxed{
\|\chi_E\widehat{\mathsf P}_E(K-z)^{-1}
\widehat{\mathsf P}_E\chi_E\|
\le\frac C{|\operatorname{Im}z|}
\exp[-cE^{3/2}\log E].
}
\tag{20}
$$

Changing the positive constant $c$ absorbs the square of (18). The same conclusion holds for the corresponding compact-source sesquilinear response and for polynomially normalized source families. In particular every polynomially small nonreal height $|\operatorname{Im}z|\ge E^{-M}$ still gives faster-than-polynomial suppression. Derivatives of order $k$ in $z$ cost at most $k!|\operatorname{Im}z|^{-k-1}$ in this model.

## Interacting boundary

The projection $\widehat{\mathsf P}_E$ does not reduce $H_3$. The parent can transfer amplitude from other child/angular components before it reaches the asymptotic channel. A formal insertion of (19) on both sides of the exact parent inverse would therefore be unjustified. Similarly, physical upper-half-plane estimates such as (20) do not bound an outgoing continuation on a different sheet.

The concrete new information is that the genuine high-first-row child eigenvectors producing the dense signed threshold rays have exponentially small direct overlap with the compact core scale, uniformly over their whole eigenspaces. This demonstrates, in the actual child system, why the large full inverse norm caused by those rays need not be seen by that compact source. The remaining required estimate is the interacting transfer through all complementary channels; (18) does not supply it or evaluate the core radiation width. Neither a parent resonance nor a parent eigenvalue is concluded.
