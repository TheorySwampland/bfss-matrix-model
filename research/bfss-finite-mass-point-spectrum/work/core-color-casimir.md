# Color Casimir and the actual Yukawa form

## Result

Let $d=N^2-1$, $D=9d$ and $N\ge3$. Rotate all nine coordinate color vectors and all sixteen fermionic color copies by the same auxiliary $SO(d)$ action. Write its self-adjoint infinitesimal generators and nonnegative Casimir as

$$
J_{ab}=L_{ab}+S_{ab},\qquad
\mathcal C=\sum_{a<b}J_{ab}^2,
\qquad
L_{ab}=-i\sum_{i=1}^9
\left(n_i^a\partial_{n_i^b}-n_i^b\partial_{n_i^a}\right),
\qquad
S_{ab}=-i\sum_{\alpha=1}^{16}\psi_{a\alpha}\psi_{b\alpha}.
\tag{1}
$$

The common sign of the coordinate and fermionic conventions can be reversed without changing any statement below. This is the combined color Casimir, not the physical gauge Casimir. Its spectral projections preserve the physical gauge-invariant space, although the auxiliary group is not a symmetry of the interacting Hamiltonian.

For the actual angular Yukawa multiplier $F$, the new full-module row bound and form inequality are

$$
\boxed{
\sum_{a<b}[J_{ab},F]^*[J_{ab},F]
\le6000Nd\,I,
}
\tag{2}
$$

$$
\boxed{
|\langle u,Fu\rangle|
\le100\sqrt{N/d}\,\|u\|\,\|\mathcal C^{1/2}u\|.
}
\tag{3}
$$

The constants are deliberately conservative. These estimates hold on the complete angular Clifford space and hence on physical vectors of every Spin(9) type and both fermion parities. They are uniform in angular multiplicity. The proof does not project to the color-invariant sector or assume a gap in the physical Hamiltonian.

As a consequence, fix $\rho>0$, put $R=\rho\mathfrak s_N$ with $\mathfrak s_N=\sqrt d\,N^{-1/6}$, and choose $\kappa_\rho>0$ sufficiently small. On the actual form restricted to

$$
\operatorname{supp}u\subset\{r\le2R\},
\qquad
u=\mathbf1_{[0,\kappa_\rho d^2]}(\mathcal C)u,
$$

there is the large positive bound

$$
\boxed{
q_{H_N}[u]\ge
\frac{(9d-2)^2}{64R^2}\|u\|^2
\asymp_\rho N^{7/3}\|u\|^2.
}
\tag{4}
$$

The nonnegative quartic potential is retained in this calculation. Equation (4) is initially a compressed-form statement. The separate [color-filter derivation](core-color-filter.md) keeps its coupling to all higher color types and proves

$$
\left\|\mathbf1_{\{r\le R\}}
\mathbf1_{\{\mathcal C\le\kappa_\rho d^2/4\}}
\mathbf1_{[0,b/(2N)]}(H_N)\right\|^2
\le C_{\rho,b}e^{-c_\rho N^{3/2}}.
\tag{4a}
$$

The same color observation holds on the whole actual low Dirichlet spectral space of any radial ball or annulus with outer radius at most $2R$. The proof uses uniformly controlled nested filters and retains the full interaction. This transfer is essential; the compressed gap alone would not prove it.

There is also an exact elementary gap for this auxiliary Casimir on the physical space. If $P_0$ is the combined color-invariant projection,

$$
\boxed{
\mathcal C\big|_{\mathrm{physical}}
\ge3(d-3)(I-P_0),
}
\tag{5}
$$

and the positive coefficient is attained by a physical constant fermionic vector. The much larger order-$d^2$ cap in (4) is the relevant new scale. These are thirty-sixth-batch derivations, pending independent review. They do not count the complementary angular space or decide the positive point-spectrum problem.

## Auxiliary color action

The simultaneous action on sixteen real fermionic color copies descends from $\operatorname{Spin}(d)$ to $SO(d)$: the sign from its fundamental loop is raised to an even power. Its generators act in addition to the ordinary orbital color generators. The Casimir in (1) commutes with the kinetic operator, radial multipliers, spatial Spin(9), and fermion parity. As a central operator for the whole auxiliary color action, it also commutes with the embedded adjoint $SU(N)$ subgroup and its invariant projection.

Thus $\mathcal C$ and its spectral filters are well defined on the physical Hilbert space. This does not require every individual auxiliary color rotation to preserve that space. The same ambient construction and restriction were used in the preceding [color-invariant observation](core-color-observation.md).

Use a trace-orthonormal Hermitian color basis. The structure constants obey

$$
\sum_{b,c}f_{abc}f_{ebc}=2N\delta_{ae}.
\tag{6}
$$

Write the actual angular Yukawa multiplier as

$$
F(n)=\sum_{i,a}n_i^aF_{ia},\qquad
\sum_i|n_i|^2=1.
\tag{7}
$$

The earlier [full Yukawa row calculation](core-low-degree-yukawa.md) proves on the entire Clifford module

$$
\sum_{i,a}F_{ia}^2\le240Nd\,I.
\tag{8}
$$

Only this established coefficient bound and the actual Clifford normalization are used from that calculation.

## Orbital commutator row

The orbital contribution is a multiplication operator:

$$
[L_{ab},F]
=-i\sum_i\left(n_i^aF_{ib}-n_i^bF_{ia}\right).
\tag{9}
$$

For any fixed spinor $\zeta$, put $T_{ia}=F_{ia}\zeta$ and $B_{ab}=\sum_i n_i^aT_{ib}$. The elementary antisymmetrization and Hilbert--Schmidt bounds give

$$
\sum_{a<b}\|B_{ab}-B_{ba}\|^2
\le2\sum_{a,b}\|B_{ab}\|^2
\le2\left(\sum_i|n_i|^2\right)
\sum_{i,a}\|T_{ia}\|^2.
\tag{10}
$$

Consequently, pointwise on the angular sphere,

$$
\boxed{
\sum_{a<b}[L_{ab},F]^*[L_{ab},F]
\le480Nd\,I.
}
\tag{11}
$$

No derivative of the spinor is present in this row.

## One Clifford color copy

Let $c_a=\sqrt2\psi_a$ be one real color Clifford copy, with $\{c_a,c_b\}=2\delta_{ab}$. For a real skew $d$ by $d$ matrix $A$, set

$$
\mathcal J(A)=-\frac i4\sum_{b,c}A_{bc}c_bc_c,
\qquad
\mathcal J_{ab}=\mathcal J(E_{ab}-E_{ba}).
\tag{12}
$$

A Clifford monomial of degree $p$ is an eigenvector for the conjugation Casimir

$$
\mathfrak C(X)=\sum_{a<b}[\mathcal J_{ab},[\mathcal J_{ab},X]]
$$

with eigenvalue $p(d-p)$. To see this directly, take distinct monomial indices. Generators with both indices inside or outside the monomial contribute zero. Each of the $p(d-p)$ mixed pairs replaces one index and returns the monomial after the second commutator. This also proves the formula in even dimension at the middle degree, whether or not that degree splits into irreducible pieces.

The square of $\mathcal J(A)$ has only Clifford degrees zero and four:

$$
\mathcal J(A)^2=\sigma_A I+Y_A,
\qquad
\sigma_A=\frac18\|A\|_{\mathrm{HS}}^2.
\tag{13}
$$

One can check the scalar coefficient after orthogonally diagonalizing $A$ into two-dimensional skew blocks. The square of each block is scalar, while the products of two different blocks have degree four.

For any self-adjoint $X$, the product rule for the conjugation Casimir is

$$
\mathfrak C(X^2)
=(\mathfrak CX)X+X(\mathfrak CX)
-2\sum_{a<b}[\mathcal J_{ab},X]^*[\mathcal J_{ab},X].
\tag{14}
$$

Apply this to $X=\mathcal J(A)$, using the degree-two and degree-four eigenvalues. It yields the exact row identity

$$
\boxed{
\sum_{a<b}
[\mathcal J_{ab},\mathcal J(A)]^*
[\mathcal J_{ab},\mathcal J(A)]
=4\mathcal J(A)^2
+\frac{d-4}{4}\|A\|_{\mathrm{HS}}^2I.
}
\tag{15}
$$

If the positive skew-block frequencies of $A$ are $\lambda_j$, then the commuting spin blocks have eigenvalues $\pm\lambda_j/2$. Hence

$$
\|\mathcal J(A)\|
\le\frac14\operatorname{Tr}|A|,
\qquad
(\operatorname{Tr}|A|)^2\le d\|A\|_{\mathrm{HS}}^2.
\tag{16}
$$

Combining (15)--(16) proves

$$
\boxed{
\sum_{a<b}
[\mathcal J_{ab},\mathcal J(A)]^*
[\mathcal J_{ab},\mathcal J(A)]
\le\frac{d-2}{2}\|A\|_{\mathrm{HS}}^2I.
}
\tag{17}
$$

The argument works in the actual representation of the full Clifford algebra even when one color copy is not treated as an independent tensor factor. It is an algebraic positive-operator estimate.

## Full spin commutator row

For one spatial label $i$, let $A_i$ be the real adjoint skew matrix of $n_i$, with either consistent sign. Equation (6) gives

$$
\|A_i\|_{\mathrm{HS}}^2=2N|n_i|^2.
\tag{18}
$$

An orthogonal change of the sixteen fermion labels diagonalizes the real symmetric $\gamma^i$. The total color generator $S_{ab}$ is unchanged. The $i$th Yukawa summand is therefore, up to a common sign,

$$
F_i=\sum_{\alpha=1}^{16}\epsilon_{i\alpha}
\mathcal J^{(\alpha)}(A_i),
\qquad \epsilon_{i\alpha}\in\{1,-1\},
\qquad
S_{ab}=\sum_{\alpha=1}^{16}\mathcal J^{(\alpha)}_{ab}.
\tag{19}
$$

Even quadratic operators from distinct real copies commute. Thus only equal-copy commutators occur in $[S_{ab},F_i]$. Cauchy--Schwarz in the sixteen terms and (17) give

$$
\sum_{a<b}\|[S_{ab},F_i]\zeta\|^2
\le128d\,\|A_i\|_{\mathrm{HS}}^2\|\zeta\|^2.
\tag{20}
$$

The fermion basis may depend on $i$; simultaneous diagonalization of different gamma matrices is unnecessary. Sum the nine spatial terms using Cauchy--Schwarz once more and (18):

$$
\boxed{
\sum_{a<b}[S_{ab},F]^*[S_{ab},F]
\le2304Nd\,I.
}
\tag{21}
$$

Finally, $[J,F]=[L,F]+[S,F]$. The positive inequality $(X+Y)^*(X+Y)\le2X^*X+2Y^*Y$ and (11), (21) give

$$
\sum_{a<b}[J_{ab},F]^*[J_{ab},F]
\le5568Nd\,I\le6000Nd\,I,
\tag{22}
$$

proving (2).

## Casimir form identity

Under simultaneous color rotation the coefficient tensor of $F$ is the physical alternating three-form $f_{abc}$. The three color indices belong to one coordinate and two fermion factors. Therefore its conjugation Casimir is exactly

$$
\boxed{
\sum_{a<b}[J_{ab},[J_{ab},F]]=3(d-3)F.
}
\tag{23}
$$

This can be proved by the same mixed-index count for an alternating three-tensor used above for Clifford monomials. The map from that tensor into the Yukawa multiplier is equivariant, so the identity passes to its image. It does not say that the physical structure constants are invariant under the larger color group.

For a smooth angular vector $u$, skew-adjointness of $[J_{ab},F]$ gives

$$
3(d-3)\langle u,Fu\rangle
=2\operatorname{Re}\sum_{a<b}
\langle J_{ab}u,[J_{ab},F]u\rangle.
\tag{24}
$$

Use (2) and Cauchy--Schwarz. Since $d\ge8$,

$$
|\langle u,Fu\rangle|
\le\frac{2\sqrt{6000Nd}}{3(d-3)}
\|u\|\|\mathcal C^{1/2}u\|
\le100\sqrt{N/d}\,
\|u\|\|\mathcal C^{1/2}u\|.
\tag{25}
$$

The commutator row is bounded, so density extends (24)--(25) to the form domain of $\mathcal C$. Equation (3) follows. In particular $P_0FP_0=0$ also follows directly, consistently with the preceding color-average proof.

## Natural-radius coercivity

The full physical Hamiltonian is $H_N=K+r^4v+rF$ with $K=-\Delta/2$ and $v\ge0$. Apply (3) on each radial sphere and then Cauchy--Schwarz in radius. Since $r$ commutes with $\mathcal C$,

$$
|\langle u,rFu\rangle|
\le100\sqrt{N/d}\,\|ru\|\,
\|\mathcal C^{1/2}u\|.
\tag{26}
$$

If $u$ has the support and spectral restriction preceding (4), then

$$
|\langle u,rFu\rangle|
\le200R\sqrt{\kappa_\rho Nd}\,\|u\|^2.
\tag{27}
$$

The ordinary $D$-dimensional Hardy inequality gives

$$
q_K[u]\ge\frac{(D-2)^2}{8}\|r^{-1}u\|^2
\ge\frac{(D-2)^2}{32R^2}\|u\|^2.
\tag{28}
$$

Choose $\kappa_\rho$ so that

$$
200R\sqrt{\kappa_\rho Nd}
\le\frac{(D-2)^2}{64R^2}.
\tag{29}
$$

Such a positive choice is uniform in $N\ge3$: $R^3\sqrt{Nd}=\rho^3d^2$ and $(9d-2)^2/d^2$ has a positive uniform lower bound. Equations (27)--(29), with the nonnegative quartic term retained, prove (4).

No physical child or eigenfunction premise occurs in this restricted form estimate. Its subsequent use on the whole low spectral range must retain color coupling; the [filter proof](core-color-filter.md) does so through the actual bounded tensor bandwidth and a double-commutator identity.

## Physical auxiliary gap

For the normalization (1), an integral dominant $SO(d)$ highest weight has Casimir

$$
c(\lambda)=\sum_{j=1}^{\lfloor d/2\rfloor}
\lambda_j(\lambda_j+d-2j).
\tag{30}
$$

All representations here descend to $SO(d)$ and hence have integral weights. The nontrivial types below $3(d-3)$ can only be the vector, its exterior square, and its symmetric traceless square. Indeed, $\lambda_1\ge3$ gives at least $3(d+1)$; $\lambda_1=2$ and $\lambda_2\ge1$ give at least $3d-3$; and weights with $\lambda_1=1$ are exterior types with Casimir $p(d-p)$. For $3\le p\le d/2$, this is at least $3(d-3)$. The possible signed last weight in even dimension has zero linear coefficient and causes no exception.

None of those first three nontrivial types contains an adjoint $SU(N)$ invariant. The vector is its nontrivial adjoint representation. An invariant bilinear form on the simple adjoint representation is a multiple of its Killing form, so the exterior square has no invariant and the symmetric square has only the trace, removed in its traceless part. Thus the physical subspace has no vectors of those three auxiliary types. This proves (5).

The bound is attained. Choose any fixed gauge-invariant complex fermion polarization, with creation operators $c_{a\beta}^*$ and its color-invariant vacuum $\Omega$. For one flavor $\beta$ the vector

$$
\zeta_f=\sum_{a<b<c}f_{abc}
c_{a\beta}^*c_{b\beta}^*c_{c\beta}^*\Omega
\tag{31}
$$

is nonzero by (6), is gauge invariant, and lies in the auxiliary $\Lambda^3\mathbb C^d$ representation. Its Casimir is $3(d-3)$. The construction only asserts a constant physical fermionic vector, not a Spin(9) singlet or a Hamiltonian eigenstate.

The physical auxiliary gap is therefore exact. The low-energy constraint furnished by (4) and its actual spectral transfer is much stronger in rank scale, while remaining a statement about angular observation rather than spectral multiplicity or global point-spectrum absence.
