# SU(2) fixed-occupation angular operator

Date: 2026-10-14. Batch 041. This note upgrades the angular estimate in [fixed-tail oscillator asymptotic](su2-fixed-tail-oscillator-asymptotic.md) from a quadratic-form estimate to a norm estimate on the actual angular/color kinetic operator. It retains the entire finite fermion module and identifies an angular–color mixed term. The unit [ENTRY.md](../ENTRY.md) was read in full. The calculation is pending independent review.

## Fixed-level derivative

Fix an admitted physical oscillator occupation $N_0$, a lower tail $(u,v,d)$, and the Spin(9) type $\lambda_a=(a,u,v,d)$. Constants below may depend on this fixed data, but not on $a$. Let $s$ be any section in the entire level-$N_0$, type-$\lambda_a$ isotypic subspace, with residual color neutrality, the color-normalizer identification, and any prescribed sign imposed. No particular multiplicity vector is selected.

At the north pole, the level fiber is a finite-dimensional subspace of

$$
L^2(\mathbb R^{16}_t)\otimes\mathscr F_{48}.
$$

Let $D$ be its canonical Spin(9)/Spin(8) connection. The connection preserves the oscillator occupation. The homogeneous-bundle Casimir identity is an operator identity:

$$
D^*D=C_9(\lambda_a)I-C_8^{\mathrm{fiber}},
\qquad C_9(\lambda_a)=a^2+7a+c_{u,v,d}.
\tag{1}
$$

The finite fiber Casimir is bounded independently of $a$. Consequently

$$
\boxed{
\|(D^*D-a^2)s\|\le C(a+1)\|s\|,
\qquad
\|Ds\|\le C(a+1)\|s\|,
\qquad
\|D^2s\|\le C(a+1)^2\|s\|.
}
\tag{2}
$$

Here $D^2$ is the covariant Hessian, including the connection on its tangent indices. One direct proof of the last estimate lifts sections to Spin(8)-equivariant functions on Spin(9). Their components belong to the fixed left Spin(9) type $\lambda_a$. Each right Lie-algebra derivative has norm at most $\sqrt{C_9(\lambda_a)}$ on that left isotypic space. Two horizontal right derivatives represent the canonical covariant Hessian on the symmetric space, giving the stated bound. Equivalently, the fixed-bundle elliptic estimate $\|D^2s\|\le C(\|D^*Ds\|+\|s\|)$ and (1) suffice.

Every component of $D^ks$, for $k\le2$, remains in the fixed oscillator fiber. Thus, for every fixed monomial $P(t,\partial_t)$,

$$
\|P(t,\partial_t)D^ks\|\le C_{P,N_0}(a+1)^k\|s\|,
\qquad k=0,1,2,
\tag{3}
$$

and

$$
\|P(t,\partial_t)(D^*D-a^2)s\|
\le C_{P,N_0}(a+1)\|s\|.
\tag{4}
$$

Local monomials can equivalently be replaced by the invariant oscillator graph norm $\|(1+H_b)^m\cdot\|$, avoiding any choice of tangent frame.

The actual angular covector is

$$
\xi=-iD+\mathcal A_F.
\tag{5}
$$

The map $\mathcal A_F$ is the horizontal spatial-spin action on all forty-eight real fermions. It is a bounded Spin(8)-intertwiner from the fermion fiber to its tangent-covector tensor product, hence canonically parallel. It need not preserve $N_0$, but it preserves the bosonic occupation and acts on a fixed finite fermion module. The same observation applies to the two off-axis color matrices $\mathsf S=(\mathsf S_2,\mathsf S_3)$, which commute with the spatial Spin(9) action. Therefore (3) remains available after inserting any fixed number of these matrices. In particular,

$$
\boxed{\|(\xi^*\xi-a^2)s\|\le C(a+1)\|s\|.}
\tag{6}
$$

This follows by expanding $\xi^*\xi=D^*D+iD^*\mathcal A_F-i\mathcal A_F^*D+\mathcal A_F^*\mathcal A_F$; the extra terms have differential order at most one. It is an operator norm statement, not an inference from $\|\xi s\|^2$.

## Exact angular operator

Use the [principal-axis geometry](su2-principal-axis-geometry.md), including its exact half-density conjugation. At fixed $r$, put

$$
y=Z/r,
\qquad B=(I_2-y^ty)^{-1},
\qquad C=(I_8-yy^t)^{-1}=I_8+yBy^t.
$$

The exact kinetic covectors in that note become

$$
\mathcal P=r^{-1}(C\xi-yB\mathsf S),
\qquad
\mathcal Q=r^{-1}(By^t\xi-B\mathsf S).
\tag{7}
$$

Define

$$
M=I_8+y(B+2B^2)y^t,
\qquad
J=2yB^2,
\qquad
L=2B^2-B.
\tag{8}
$$

Expansion of the positive squares gives the actual angular/color differential operator, with the Hamiltonian kinetic coefficient $1/2$:

$$
\boxed{
T_{\mathrm{ang}}(r)
=\frac1{2r^2}
\left[
\xi^*M\xi-\xi^*J\mathsf S
-\mathsf S^*J^*\xi+\mathsf S^*L\mathsf S
\right].
}
\tag{9}
$$

All stars are formal adjoints in the exact flattened measure at fixed $r$. Thus (9) specifies the ordering even when the finite color matrices do not commute. It follows first on smooth sections supported in a separated principal cone and then on the corresponding operator core.

As bundle maps with the indicated tangent and color indices, $M,J,L$ are canonically parallel. This means that their covariant derivative in $e$ vanishes: their dependence on the fast variable is Spin(8)-equivariant, and the connection transports that variable and the tensor indices together. The same holds for the density $j(r,Z)$. Consequently neither the angular adjoints in (9) nor half-density conjugation introduces a fast derivative of these coefficients. There is no radial–angular principal mixed derivative, and there is no additional fast–angular principal mixed derivative beyond the local-coordinate terms already encoded by the covariant connection $D$.

There is, however, a genuine first-order angular–color term. The leading expansion of the cross term in the unhalved kinetic operator is

$$
-2r^{-3}\bigl(\xi^*Z\mathsf S+\mathsf S^*Z^t\xi\bigr).
\tag{10}
$$

It is included in (9); omitting it from an exact operator formula would be incorrect.

## Uniform residual

Fix $0<\eta<1$ and work in $|Z|^2\le\eta r^2$. Under the unitary oscillator scaling

$$
(U_rs)(e,Z)=r^4s(e,r^{1/2}Z),
\qquad y=r^{-3/2}t,
$$

the coefficient bounds are

$$
\|M-I\|\le C_\eta r^{-3}|t|^2,
\qquad
\|J\|\le C_\eta r^{-3/2}|t|,
\qquad
\|L\|\le C_\eta.
\tag{11}
$$

For rigorously supported vectors choose a smooth invariant cutoff $\chi_r(t)=\chi(|t|^2/r^3)$, equal to one near zero and supported in $|t|^2<\eta r^3$. Its angular covariant derivative vanishes. Write $s_r=\chi_rs$. Equations (2)–(6), (9), and (11) yield, for $r\ge1$,

$$
\boxed{
\left\|
\left(U_r^{-1}T_{\mathrm{ang}}(r)U_r-\frac{a^2}{2r^2}\right)s_r
\right\|
\le C\left[
\frac{a+1}{r^2}
+\frac{(a+1)^2}{r^5}
+\frac{a+1}{r^{7/2}}
\right]\|s\|.
}
\tag{12}
$$

The three terms respectively bound the fixed-fiber Casimir/fermion connection and bounded color square, the quadratic angular-metric correction, and the angular–color mixed term. For example, the second is bounded by $Cr^{-5}\|\langle t\rangle^2(D^2s,Ds,s)\|$, while the third is bounded by $Cr^{-7/2}\|\langle t\rangle(Ds,s)\|$. These are direct bounds on the output vector of the differential operator.

The norm on the left of (12) can also be replaced by any fixed oscillator graph norm, with a different constant. Differentiating its coefficient functions in $t$ retains the orders in (11), with a polynomial weight in $t$; the derivative bounds (3)–(4) then apply. Cutoff derivatives are supported in a Gaussian tail, so their contribution is exponentially small. Uniformly over the entire fixed-level isotypic space, $\|s_r\|=\|s\|(1+O(e^{-cr^3}))$, after reducing $c>0$ if necessary.

For $r\asymp a^{2/3}$, the right side of (12) is

$$
O(a^{-1/3})+O(a^{-4/3})+O(a^{-4/3})=O(a^{-1/3}).
\tag{13}
$$

Thus the angular/color part supports the proposed $O(a^{-1/3})$ full quasimode residual. A spectral-distance conclusion still requires the radial, fast oscillator, potential, Yukawa, and cutoff residuals of the same actual trial vector, together with a justified identification of the spectral subset being approximated. No statement about the full residual or point spectrum follows from the present angular calculation alone.
