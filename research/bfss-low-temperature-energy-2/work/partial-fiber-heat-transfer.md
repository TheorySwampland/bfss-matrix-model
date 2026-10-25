# Partial fiber heat transfer

A uniform heat bound for a family of frozen quantum fibers can be integrated over retained coordinates without differentiating a fiber diagonalization or a favorable spinor. The required premise is an actual form lower bound with ordinary retained kinetic energy. This distinguishes coefficient variation inside an already separated fiber Hamiltonian from the still unproved separation of the physical BFSS Hamiltonian.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The analytic input is the sliced Golden–Thompson inequality, stated and used in [Carlen–Frank–Larson, Section 4](https://link.springer.com/article/10.1007/s11005-025-01938-9#Sec4). The finite-radius and rank accounting below specialize that inequality to the current chart problem. This note has not undergone independent review.

## Fixed product chart

Let \(\Omega\subset\mathbb R^d\) be a bounded open set, let \(\mathscr K\) be a fixed separable fiber Hilbert space, and let \(F(b)\) be a measurable family of self-adjoint operators on \(\mathscr K\), uniformly bounded below. Suppose the form sum

\[
K=-a\Delta_{\Omega,D}\otimes1+
\int_\Omega^\oplus F(b)\,db,\qquad a>0,
\tag{1}
\]

is densely defined and closed. It is enough, for example, that the nonnegative shifted fiber forms have a common dense form core and measurable coefficients. Assume that

\[
\int_\Omega \operatorname{Tr}_{\mathscr K}
e^{-\beta F(b)}\,db<\infty.
\tag{2}
\]

Then

\[
\boxed{
\operatorname{Tr}e^{-\beta K}
\le(4\pi a\beta)^{-d/2}
\int_\Omega\operatorname{Tr}_{\mathscr K}
e^{-\beta F(b)}\,db.
}
\tag{3}
\]

Indeed, split (1) into its retained Dirichlet Laplacian \(A\) and its decomposable fiber operator \(B\). Golden–Thompson gives

\[
\operatorname{Tr}e^{-\beta(A+B)}
\le\operatorname{Tr}
\left(e^{-\beta A/2}e^{-\beta B}e^{-\beta A/2}\right).
\]

The latter trace equals

\[
\int_\Omega k_{\Omega,a\beta}(b,b)
\operatorname{Tr}_{\mathscr K}e^{-\beta F(b)}\,db.
\]

The Dirichlet heat kernel satisfies
\(k_{\Omega,a\beta}(b,b)\le(4\pi a\beta)^{-d/2}\), proving (3). Uniform lower shifts and finite-rank or spectral truncation justify the same statement for unbounded fiber operators under (2).

Suppose an actual chart Hamiltonian \(H_{\rm chart}\), after a specified unitary density change, has an isometric form-domain inclusion into the product space and satisfies

\[
H_{\rm chart}\succeq K-E_*.
\tag{4}
\]

The inclusion may impose additional Dirichlet boundaries or a physical gauge constraint. Min–max and (3) imply

\[
\boxed{
\operatorname{Tr}_{\rm chart}e^{-\beta H_{\rm chart}}
\le e^{\beta E_*}(4\pi a\beta)^{-d/2}
\int_\Omega\operatorname{Tr}_{\mathscr K}
e^{-\beta F(b)}\,db.
}
\tag{5}
\]

Thus restricting to physical states cannot enlarge this upper bound. The premise includes the correct norm and density of those states; an informal identification of a slice with the product space is insufficient.

## Retained radius cost

If \(\Omega\) lies in a Euclidean ball of radius \(L\), then

\[
|\Omega|\le\frac{\pi^{d/2}L^d}{\Gamma(d/2+1)}
\le\left(\frac{2\pi eL^2}{d}\right)^{d/2}.
\tag{6}
\]

Let
\(\sup_{b\in\Omega}\log\operatorname{Tr}_{\mathscr K}
e^{-\beta F(b)}\le A\).
Equations (5)–(6) yield the convenient positive bound

\[
\boxed{
\log Z_{\rm chart}(\beta)
\le\beta E_*+A+
\frac d2\log\left(1+\frac{eL^2}{2a\beta d}\right).
}
\tag{7}
\]

The added \(1\) only weakens the volume estimate and avoids a negative displayed entropy term. For \(d=0\), omit the retained-coordinate factor.

In original matrix coordinates, ordinary kinetic energy has
\(a=1/(2N)\). If the retained coordinates obey
\(L^2\le C N R^2\), (7) becomes

\[
\log Z_{\rm chart}(\beta)
\le\beta E_*+A+
\frac d2\log\left(1+
\frac{C N^2R^2}{\beta d}\right).
\tag{8}
\]

Equivalently, after \(q=\sqrt N\,b\), the kinetic coefficient is \(1/2\) and the radius squared is at most \(C N^2R^2\). There is no extra \(N\)-dependent coordinate Jacobian beyond the displayed heat-volume factor.

For fixed positive \(\beta\), write \(\ell=\log(e+D)\). If

\[
d\le C_0\frac{N^2}{\ell},\qquad
R\le C_1(1+D)^p
\tag{9}
\]

with fixed \(C_0,C_1,p\), then

\[
\frac d2\log\left(1+
\frac{C N^2R^2}{\beta d}\right)\le C_\beta N^2.
\tag{10}
\]

To see this without losing \(N^2\log N\), set \(x=d/N^2\). The function
\(x\mapsto x\log(1+A/x)\) is increasing on \(x>0\), so its maximum under (9) occurs at \(x=C_0/\ell\). At that point its logarithm is \(O_\beta(\ell+\log\ell)\).

## Fiber choice

Equation (3) uses only the scalar function
\(b\mapsto\operatorname{Tr}e^{-\beta F(b)}\).
Its proof does not differentiate eigenvectors, frequencies, Williamson transformations or spinors used to estimate that trace. In particular, suppose that for each fixed \(b\) a frozen argument proves

\[
\operatorname{Tr}e^{-\beta F(b)}
\le e^{A}
\tag{11}
\]

by choosing a favorable constant spinor \(v_b\) or a fiberwise unitary. The estimate (11) may be inserted in (5) even if those auxiliary choices vary discontinuously with \(b\). They are not being applied as a unitary transformation to the full differential operator.

This does not justify replacing the actual \(F(b)\) in (4) by an arbitrary selected single-supercharge square. If a selected square is the fiber comparison, its form relation to the actual fiber must already be proved. Likewise, a lower bound for one full supercharge with a constant spinor does not automatically retain the separate positive term \(a|\nabla_b|^2\) in (1).

The [charged frozen heat](spinor-averaged-charged-heat.md) and [fixed Coulomb fast heat](frozen-coulomb-fast-heat.md) results can therefore be used pointwise once the actual decomposition (4) is available on a fixed product chart. Uniformity of an arbitrarily chosen diagonalization is not an additional requirement of this transfer step.

## Positive spectrum and a warmer comparison

If the actual Dirichlet Hamiltonian also satisfies \(H_{\rm chart}\ge0\), a large scalar loss in (4) need not be paid at the final inverse temperature. Combine \(H_{\rm chart}\ge0\) and (4) directly:
\(\beta H_{\rm chart}\succeq\tau K-\tau E_*\).
Min–max then gives

\[
\boxed{
Z_{\rm chart}(\beta)
\le e^{\tau E_*}\operatorname{Tr}e^{-\tau K},
\qquad0<\tau\le\beta.
}
\tag{12}
\]

Indeed, \(\beta H-\tau K=(\beta-\tau)H+\tau(H-K)\succeq-\tau E_*\). This argument requires positivity of the complete actual operator, not of a discarded component. A known floor \(H_{\rm chart}\ge-E_0\) instead inserts the additional factor \(e^{(\beta-\tau)E_0}\).

Combining (12) with (3) and (6) gives

\[
\log Z_{\rm chart}(\beta)
\le\tau E_*+
\sup_b\log\operatorname{Tr}e^{-\tau F(b)}
+\frac d2\log\left(1+\frac{eL^2}{2a\tau d}\right).
\tag{13}
\]

For example, suppose \(E_*\le C N^2D^p\), the retained dimension and radius satisfy (9), and the frozen fiber trace is bounded by \(e^{C N^2}\) at
\(\tau=\min\{\beta,D^{-p}\}\).
Then (13) is \(O_\beta(N^2)\): warming contributes only \(p\log D\) to the retained-coordinate logarithm. A scalar floor polynomial in \(D\) is therefore harmless under these joint hypotheses.

The fiber heat premise at this warmer temperature is essential. A bound known only on a fixed compact positive inverse-temperature interval does not supply it. For a scalar-center completed oscillator cloud with distances of order \(D\), the choice \(\tau\asymp D^{-1}\) retains order-one oscillator heat arguments; a faster warming generally requires additional small-frequency control.

## Shared fermion space

All fermions, an external charged module, or an auxiliary quantum system may remain inside the single fiber space \(\mathscr K\). No tensor factorization among their overlapping color supports is assumed in (3). Their complete trace must then be included in (11).

If some retained Hamiltonian is replaced by free retained kinetic energy, that replacement must be a proved form lower bound, with its scalar loss included in \(E_*\). Positivity of a retained nonlinear Dirac square alone does not permit retaining its full kinetic part for free. The separate positive-spectrum counting method is useful precisely when such a kinetic replacement would be too expensive.

For a varying domain in the fiber coordinates, (5) is applicable after a justified enlargement to a fixed fiber domain and a valid form comparison there. Moving hard/weak projectors and coordinate-dependent Coulomb slices are not covered simply by labeling them \(F(b)\).

## Boundary

This transfer closes the integration step for an already established physical lower decomposition. It requires neither an adiabatic theorem nor a differentiated frozen basis. The missing BFSS step is still (4), with its full potential, Yukawa term, eliminated gauge momentum, density and mixed kinetic connection controlled on a chart whose retained dimension and radius meet (9).

The estimate supplies no fixed-mass rank limit, no removal of the scalar regulator, and no low-temperature coefficient.
