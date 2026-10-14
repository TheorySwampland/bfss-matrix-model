# Quartic minimal domain

Date: 2026-10-14. Batch: 037. Status: a proved abstract criterion, a proved scalar counterexample to an extension-based shortcut, and a conditional transfer statement. The full 45-mode normal operator has not been assigned or proved to have a self-adjoint realization here. The unit [ENTRY](../ENTRY.md) was read fully. The unchanged results of [averaged cubic core](averaged-cubic-core.md) and [squeezed quantum core](squeezed-quantum-core.md) are accepted inputs.

## Result

The spectral theorem for an arbitrarily chosen self-adjoint extension of an inverted quartic does **not** supply the compactly supported normal profiles needed to improve the scaled residual from $O(h^{4/3})$ to $o(h^{4/3})$.

The exact relevant condition is

$$
\varepsilon\in\sigma_{\mathrm{ap}}(K_{\min})\cap\mathbb R,
\qquad
K_{\min}=\overline{K|_{\mathcal D_0}},
\tag{1}
$$

where $\mathcal D_0$ is the actual compactly supported smooth equivariant section domain. Equivalently, there must be unit $\phi_j\in\mathcal D_0$ with

$$
\|(K-\varepsilon)\phi_j\|\longrightarrow0.
\tag{2}
$$

Formal symmetry, existence of a self-adjoint extension, and nonempty spectrum of that extension do not imply (1). There is a particularly relevant counterexample: for

$$
L=-\frac{d^2}{dx^2}-x^4,
\qquad \mathcal D_0=C_c^\infty(\mathbb R),
\tag{3}
$$

every fixed real $\varepsilon$ has a strictly positive lower bound

$$
\|(L-\varepsilon)\phi\|\ge c_\varepsilon\|\phi\|,
\qquad \phi\in C_c^\infty(\mathbb R).
\tag{4}
$$

Nevertheless this minimal operator has deficiency indices $(2,2)$, and its self-adjoint extensions have discrete real eigenvalues. A proof of (4), requiring no extension choice, appears below.

There are also valid sufficient criteria. Essential self-adjointness on the inherited domain would make every spectral point usable. With finite equal deficiency indices, a point in the essential spectrum of one self-adjoint extension is usable even if the minimal operator is not self-adjoint. Neither property has been established for the full normal operator.

## Inherited domain

The slow variables are

$$
Q=h^{1/3}y,\qquad P_s=h^{2/3}D_y,
\qquad D_y=-i\partial_y.
\tag{5}
$$

The accepted kinetic form has coefficients $1$ in five directions, $-\mu$ in seven directions, $-3\mu/2$ in three directions, and $1/2$ in thirty directions. Thus its differential contribution is

$$
K_2=\frac12|D_s|^2-\frac\mu2|D_c|^2
-\frac{3\mu}{4}|D_a|^2+\frac14|D_b|^2.
\tag{6}
$$

The weighted-degree-four operator need not consist only of (6) plus a quartic scalar multiplication. The exact cubic phase shifts $D_y$ by a quadratic function; momentum-containing cubic terms, ordering corrections, the linear transverse fermion matrix, and the fixed-type group action may contribute at this same weight. “Order four” here means weighted order, not differential order four. The domain question belongs to the complete averaged, transported operator, including all these terms.

Let $\mathscr H$ denote the Hilbert space of normal sections with the required stabilizer covariance, fixed ordinary Spin(9) type, canonical-conjugation sign, and half-return identification. In a body-frame description this can be represented by a closed equivariant subspace of a vector-valued $L^2(\mathbb R^{45})$; the finite-dimensional coefficient space must include the relevant intertwiner data. Write

$$
\mathcal D_0=C_c^\infty(\mathbb R^{45};\mathscr W)
\cap\mathscr H.
\tag{7}
$$

This notation is conditional on the normal-form reduction having identified $\mathscr W$ and all the covariance conditions. It does not replace them by an unconstrained scalar space. Compact-group averaging of smooth compact approximants, using an invariant radial cutoff, proves density in the equivariant subspace when these are the prescribed compact actions.

Once the complete differential expression $K$ preserves (7) and is formally symmetric in the inherited measure and bundle metric, $K_0=K|_{\mathcal D_0}$ is densely defined, symmetric, and closable. Its closure $K_{\min}$ is the inherited minimal operator. Its adjoint is the maximal distributional realization in that same Hilbert sector, subject to the usual local regularity interpretation appropriate to the actual differential expression. The indefinite kinetic form prevents importing an elliptic $H^2_{\mathrm{loc}}$ domain description without proof.

Define the deficiency indices by

$$
n_\pm=\dim\ker(K_{\min}^*\mp i).
\tag{8}
$$

The closure is self-adjoint exactly when both indices vanish. A self-adjoint extension exists exactly when the indices agree, including the possibility that both are infinite. These statements concern domains. A Hermitian polynomial symbol alone does not settle them. A sector-preserving antiunitary commuting with $K_0$ would prove equality of the indices, but the unitary canonical-conjugation sign in the accepted construction does not itself provide such an antiunitary. Standard extension facts are recorded in Teschl, [*Mathematical Methods in Quantum Mechanics*, first edition, §2.6, Theorems 2.26 and 2.28](https://www.mat.univie.ac.at/~gerald/ftp/book-schroe/schroe.pdf).

## Exact spectral criterion

For a closed symmetric operator $S=K_{\min}$ define

$$
m(\varepsilon)
=\inf_{\substack{\phi\in\mathcal D_0\\\|\phi\|=1}}
\|(K-\varepsilon)\phi\|.
\tag{9}
$$

The following are equivalent:

1. $m(\varepsilon)=0$.
2. Equation (2) holds.
3. $\varepsilon\in\sigma_{\mathrm{ap}}(S)$.

The only point needing attention is the domain in item 3. By definition $\mathcal D_0$ is a graph core for $S$. Approximate each domain vector in both norm and its $S$ image, then normalize. This converts any approximate eigenvector sequence in $D(S)$ into (2). Conversely $S$ agrees with $K$ on $\mathcal D_0$.

For symmetric $S$, $m(\varepsilon)>0$ means $S-\varepsilon$ is injective with closed range. It need not be onto: the orthogonal complement of that range is $\ker(S^*-\varepsilon)$. Thus a real number can belong to the spectrum of a symmetric operator because its range is not dense while still satisfying the strict lower bound in (9). The self-adjoint spectral criterion cannot be substituted for this statement.

If $A$ is any self-adjoint extension, then

$$
\sigma_{\mathrm{ap}}(S)\cap\mathbb R\subset\sigma(A).
\tag{10}
$$

Indeed every minimal-domain approximate vector is also an $A$-domain vector. The reverse inclusion need not hold. In particular, an extension eigenvector outside $D(S)$ cannot be approximated by $\mathcal D_0$ in graph norm. An $L^2$ cutoff approximation is insufficient, since the residual also contains $[K,\chi_R]\psi$.

The function $m$ is 1-Lipschitz: the triangle inequality gives

$$
|m(\varepsilon)-m(\varepsilon')|
\le |\varepsilon-\varepsilon'|.
\tag{11}
$$

Consequently strict positivity at every point of a compact real energy interval gives a uniform positive lower bound on that interval. Allowing a bounded moving center does not evade such an obstruction.

## Inverted-quartic obstruction

Here is a direct proof for (3). For any fixed complex $z$, all solutions of

$$
u''+(x^4+z)u=0
\tag{12}
$$

are square integrable at both ends. To verify the assertion at $+\infty$, put $t=x^3/3$ and $u(x)=x^{-1}w(t)$. Direct differentiation gives

$$
w''(t)+[1+a_z(t)]w(t)=0,
\qquad
a_z(t)=z(3t)^{-4/3}+2(3t)^{-2}.
\tag{13}
$$

The function $a_z$ is integrable on every tail. Variation of constants around $w''+w=0$, followed by Gronwall's inequality, bounds $w$ and $w'$ on that tail for every solution. Hence $u(x)=O(x^{-1})$, which is square integrable. The substitution $x\mapsto-x$ proves the assertion at the other end. Smoothness through every finite point gives $u\in L^2(\mathbb R)$.

Fix a real $\varepsilon$ and choose real global fundamental solutions $u_\varepsilon,v_\varepsilon$ with Wronskian

$$
u_\varepsilon v_\varepsilon'
-u_\varepsilon'v_\varepsilon=1.
\tag{14}
$$

For $\phi\in C_c^\infty(\mathbb R)$ and $f=(L-\varepsilon)\phi$, variation of constants starting to the left of its support yields

$$
\phi(x)=\int_{-\infty}^{x}
\bigl[u_\varepsilon(x)v_\varepsilon(t)
-v_\varepsilon(x)u_\varepsilon(t)\bigr]f(t)\,dt.
\tag{15}
$$

Both solutions are in $L^2$. The integral kernel in (15) is therefore Hilbert–Schmidt, with norm at most $2\|u_\varepsilon\|\|v_\varepsilon\|$. It follows that

$$
\boxed{\quad
\|\phi\|\le
2\|u_\varepsilon\|\|v_\varepsilon\|
\|(L-\varepsilon)\phi\|.
\quad}
\tag{16}
$$

This proves (4) and the stronger statement

$$
\sigma_{\mathrm{ap}}(L_{\min})\cap\mathbb R=\varnothing.
\tag{17}
$$

The numerical range supplies no substitute. In this same example, rapidly oscillating compact profiles have arbitrarily large positive expectation, while translating a fixed compact profile far out gives arbitrarily negative expectation. By continuity the Rayleigh expectation takes every real value, even though (17) holds. Selecting an expectation value does not make the residual norm small. The bound also extends to Schwartz profiles, since ordinary compact cutoffs approximate them in the graph norm of this polynomial expression.

The same solution calculation shows $\dim\ker(L_{\min}^*-z)=2$ for every nonreal $z$, so the deficiency indices are $(2,2)$. At a real $\varepsilon$, the adjoint kernel still has dimension two. Bound (16) extends to $D(L_{\min})$ by closure, proving that its real kernel is zero and its range is closed with codimension two. Thus every real $\varepsilon$ is in its residual spectrum, although none is in its approximate-point spectrum.

The endpoints are limit-circle. Self-adjoint extensions impose boundary conditions at infinity and have compact resolvent. This can also be seen from the $L^2$ fundamental solutions and their Green kernels; a separated extension has a Hilbert–Schmidt resolvent, and the resolvent difference for another extension has rank at most two. For the standard limit-circle and compact-resolvent statements see Teschl, [§9.2, Theorems 9.9–9.10](https://www.mat.univie.ac.at/~gerald/ftp/book-schroe/schroe.pdf), and the primary treatment by Yafaev, [*Second-Order Differential Operators in the Limit Circle Case*, §2 and Corollary 3.8](https://arxiv.org/pdf/2105.08641).

An extension eigenfunction is thus square integrable but has nonzero boundary data forbidden by the minimal domain. This is precisely why the eigenvalue of that extension does not yield (2). Restricting the scalar example to its even or odd subspace does not repair the issue: the lower bound (16) holds on each subspace as well.

The same obstruction holds for $aD_x^2-bx^4$ with $a,b>0$, by a unitary dilation and multiplication by a positive constant. It is directly relevant to attempts to use the known positive-kinetic, negative-quartic commuting direction. It does **not** prove that the full 45-mode operator has (17). A classical slice is a measure-zero set, not automatically a reducing $L^2$ subspace. Coupling, the ten negative kinetic directions, and the equivariant bundle can change both deficiency and spectrum.

## Sufficient route

Two precise abstract routes are available.

**Essential self-adjointness.** If $K_0$ is essentially self-adjoint on the actual equivariant domain, then $S=K_{\min}$ is self-adjoint. At any $\varepsilon\in\sigma(S)$, spectral projections on shrinking intervals supply unit vectors with residual tending to zero. The graph-core argument then gives (2). A nonzero Hilbert space has a nonempty self-adjoint spectrum. Essential self-adjointness is the substantive unproved hypothesis here.

**Finite deficiency with essential spectrum.** Suppose $S$ is closed symmetric with $n_+=n_-=n<\infty$, and let $A$ be one self-adjoint extension. If $\varepsilon\in\sigma_{\mathrm{ess}}(A)$, then $\varepsilon\in\sigma_{\mathrm{ap}}(S)$. Here is a proof which also explains the finite-deficiency requirement.

The vector-space quotient $D(A)/D(S)$ has dimension $n$, by the extension domain decomposition. For every $\delta>0$, the spectral subspace

$$
\mathscr E_\delta
=\operatorname{Ran}\mathbf1_{(\varepsilon-\delta,\varepsilon+\delta)}(A)
\tag{18}
$$

is infinite dimensional. Every vector in it lies in $D(A)$ because the spectral interval is bounded. The map from $\mathscr E_\delta$ to the $n$-dimensional quotient has a nontrivial kernel. Choose a unit $f_\delta\in\mathscr E_\delta\cap D(S)$. Then

$$
\|(S-\varepsilon)f_\delta\|
=\|(A-\varepsilon)f_\delta\|\le\delta.
\tag{19}
$$

Approximation in the minimal graph core proves (2). The same argument allows orthogonality to any prescribed finite-dimensional subspace, if a weakly zero sequence is desired. Neither infinite deficiency nor a discrete eigenvalue of an extension permits this dimension argument. The scalar inverted quartic has finite deficiency but empty essential spectrum, consistent with (17).

More generally, an explicitly constructed self-adjoint reducing restriction whose domain lies in $D(S)$ would suffice at one of its spectral points. No such reducing restriction follows just by setting unwanted classical coordinates equal to zero.

The global self-adjointness of the physical BFSS operator does not, by itself, establish essential self-adjointness of the effective expression. Even the operators $-\partial_x^2-\chi(x/R)x^4$, with a fixed smooth compact cutoff $\chi=1$ near zero, are self-adjoint on $H^2$ with $C_c^\infty$ cores for every finite $R$, and agree with (3) on each fixed compact set for sufficiently large $R$. Their local convergence does not make the limiting minimal operator self-adjoint. To select an extension from the physical problem requires an additional global convergence or matching argument.

## Slow diagonal

Assume separately that the weighted-degree-four averaging, matrix transport, and orbit identification produce an actual transfer map $J_h$ on $\mathcal D_0$ satisfying, along the accepted fast quantization sequence,

$$
\|J_h\phi\|\longrightarrow\|\phi\|,
$$

$$
\left\|
h^{-4/3}(P_h-E_h^0)J_h\phi-J_hK\phi
\right\|\longrightarrow0
\quad\text{for every fixed }\phi\in\mathcal D_0.
\tag{20}
$$

Here $E_h^0$ includes all lower-order fast/scalar terms required by that construction. The transfer includes any first slow corrector needed to remove the oscillatory degree-four coefficient; it is not supplied merely by the existing $O(h^{4/3})$ bound. Equation (20) must also retain the actual symmetry sector, compact physical cutoff, and the appropriate localization estimates.

If (2) is then proved, a subsequence $h_j\downarrow0$ can be chosen so slowly relative to the profile index that

$$
\|J_{h_j}\phi_j\|=1+o(1),
\qquad
\|(P_{h_j}-E_{h_j}^0-h_j^{4/3}\varepsilon)
J_{h_j}\phi_j\|=o(h_j^{4/3}).
\tag{21}
$$

For each fixed $j$, use (20) on both $\phi_j$ and $(K-\varepsilon)\phi_j$, and choose a sufficiently late member of the fast sequence to make all corresponding errors less than $1/j$. Normalization then gives the asserted unit vectors. No uniform bound over all profiles is needed for existence of a subsequence.

This diagonal choice matters when $\phi_j$ escapes to infinity in effective $y$ space. If $R_j$ contains its support, impose additionally

$$
h_j^{1/3}R_j\longrightarrow0.
\tag{22}
$$

Choose $h_j$ small enough to control the derivative and moment constants used by the transfer, including

$$
h_j^{2/3}\|D_y\phi_j\|\longrightarrow0
\tag{23}
$$

and the corresponding phase-shifted momentum and finitely many higher seminorms. Each constant is finite for a fixed smooth compact profile, so a diagonal choice can enforce these conditions together with arbitrarily many successive localization bounds. Effective escape is therefore compatible with shrinking physical transverse support when the diagonal is chosen correctly. Taking an unrelated fast sequence and a rapidly escaping profile sequence is not sufficient.

For an indefinite differential operator, a weakly zero approximate sequence can also lose compactness by high-frequency oscillation while remaining in a bounded configuration region. “Weyl sequence” does not imply spatial escape. Both kinds of loss must be considered in the localization estimates.

At $E=h^{-4/3}$, (21) would give vanishing absolute original-energy residual centered at $h^{-4/3}E_h^0+\varepsilon$. It would still be a quasimode statement. Neither an approximate-point spectral argument nor the slow diagonal solves the separate exact radiation/matching equation.

## Status

The useful next target is to determine whether the **complete equivariant** normal operator satisfies $m(\varepsilon)=0$ at one real $\varepsilon$. A proof may use an actual self-adjoint core theorem, a finite-deficiency essential-spectrum argument, or a direct compact-profile construction. The known kinetic signature and negative quartic coefficient do not decide this target. An arbitrary inverted-quartic extension cannot be used to bypass it.

## Batch 038 continuation

Batch 038 adds a [fixed-support residual floor](characteristic-normal-profile.md) for the complete polynomial normal operator, uniform over real energy, and an [actual flat-cone packet obstruction](flat-core-channel-obstruction.md). These do not classify the real approximate spectrum of the inherited minimal closure. They show why any successful compact-profile sequence must have growing effective support and more than one fixed transverse profile.
