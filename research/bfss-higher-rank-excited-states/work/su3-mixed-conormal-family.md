# SU(3) mixed conormal family

Date: 2026-10-23. Batch: 090. Mixing all actual unit-ball Dirichlet energies removes the single-level algebraic zero away from that level, but the resulting complete conormal-source family still measures only the physical boundary value. Its natural weighted sum has an exact volume and Poisson representation. It separates a physical point eigenspace away from the actual ball Dirichlet spectrum; at a coincident level it retains a precisely identified nodal obstruction. No existence of such a physical nodal eigenstate is asserted. These deductions await independent review.

The research [entry](../ENTRY.md) was read fully. The core and full physical source domains are [retained core conormal](su3-retained-core-conormal.md) and [matched conormal response](su3-matched-conormal-response.md). The accepted conormal estimate is [retained core residue](su3-retained-core-residue.md). The large physical capture discussed at the end is [linear energy capture](su3-linear-energy-capture.md). All Dirichlet levels below belong to the same actual physical ball; no model eigenbasis or child-channel substitute is used.

## Complete actual source family

Let \(H=H_3^{\rm phys}\), \(\Omega=\{\rho<1\}\), \(\Sigma=\partial\Omega\), and \(H_D=H_{\Omega,D}\). Write the complete physical Dirichlet resolution as

\[
L^2(\Omega)^{\rm phys}=\widehat\bigoplus_{\lambda\in\sigma(H_D)}Z_\lambda,
\qquad P_\lambda:L^2(\Omega)^{\rm phys}\to Z_\lambda.
\tag{1}
\]

Each eigenspace retains every fermion, gauge and ordinary component at that level. Let \(J_\lambda\) be zero extension of \(Z_\lambda\) into the full physical form domain, let \(\tau\) be the physical trace at \(\Sigma\), and use the outward conormal \(B_\lambda=\partial_n/2\). The actual surface column is

\[
F_\lambda=\tau^*B_\lambda=(H-\lambda)J_\lambda:
Z_\lambda\longrightarrow\mathscr V^*,
\qquad \mathscr V=D(H^{1/2}).
\tag{2}
\]

No \(L^2\) regularity is assigned to this surface distribution. Its pairings below are the physical form-dual pairings.

For an actual point eigenvector \(H\psi=E\psi\), write

\[
u=\psi|_\Omega,\qquad h=\tau\psi.
\tag{3}
\]

The form identity (2), or the elementary interior Green identity, gives for every actual Dirichlet level

\[
\boxed{F_\lambda^*\psi
=(E-\lambda)P_\lambda u
=B_\lambda^*h.}
\tag{4}
\]

Thus a different source energy \(\lambda\ne E\) accesses the corresponding interior coefficient. However, every such access is through the same boundary value \(h\). Mixing energies does not create an independent normal-derivative observation.

## Exact weighted sum

Let \(\mathcal P_D(-1)h\) be the actual interior solution of

\[
(H_3+1)v=0\text{ in }\Omega,\qquad v|_\Sigma=h.
\tag{5}
\]

The negative energy is fixed; \(H_D\ge0\) makes this a well-defined bounded-domain Poisson problem. Green's identity at (5) gives

\[
P_\lambda\mathcal P_D(-1)h
=-\frac{B_\lambda^*h}{1+\lambda}.
\tag{6}
\]

Completeness of the actual physical Dirichlet resolution proves convergence and the identity

\[
\boxed{\sum_\lambda\frac{\|B_\lambda^*h\|^2}{(1+\lambda)^2}
=\|\mathcal P_D(-1)h\|_{L^2(\Omega)}^2.}
\tag{7}
\]

It holds on the full physical trace space. In particular the complete family of conormals is separating there: every term on the left vanishes if and only if \(h=0\). This is proved from the actual Poisson problem, rather than assumed as a boundary completeness property.

For the physical eigenvector in (3), put \(p=1+E\). Subtracting the zero-boundary solution of the inhomogeneous interior equation gives

\[
\mathcal P_D(-1)h
=\bigl[I-p(H_D+1)^{-1}\bigr]u.
\tag{8}
\]

Equations (4), (7)--(8) yield the complete quantitative identity

\[
\boxed{\begin{aligned}
\mathcal O_E(\psi)
&:=\sum_\lambda\frac{\|F_\lambda^*\psi\|^2}{(1+\lambda)^2}\\
&=\sum_\lambda\frac{(E-\lambda)^2}{(1+\lambda)^2}\|P_\lambda u\|^2\\
&=\bigl\|[I-p(H_D+1)^{-1}]u\bigr\|^2
=\|\mathcal P_D(-1)\tau\psi\|^2.
\end{aligned}}
\tag{9}
\]

No finite energy window has been imposed on the core basis. The full physical eigenspace, including any degeneracy, may be used in (9), so polarization gives its entire observation Gram.

For domain clarity, let \(J\) denote zero extension from \(L^2(\Omega)\) into the physical Hilbert space. The normalized family can be assembled into the bounded form-dual column

\[
\mathcal F=(H+1)J(H_D+1)^{-1}-J.
\tag{10}
\]

Its restriction to \(Z_\lambda\) is \((1+\lambda)^{-1}F_\lambda\). In (10), \(J(H_D+1)^{-1}\) has values in the physical form domain before \(H+1\) is applied as a form map. In fact its norm from \(L^2(\Omega)\) to \(\mathscr V\) is at most one, because zero extension preserves the Dirichlet form. The two terms in (10) consequently give \(\|\mathcal F\|_{L^2(\Omega)\to\mathscr V^*}\le2\). Thus (9) does not sum undefined operator-domain boundary distributions. No convergence of the unweighted conormal sum is asserted.

## Off-level estimate and nodal kernel

For \(\varepsilon>0\), let \(P_{E,\varepsilon}\) be the actual Dirichlet spectral projection onto \(|\lambda-E|<\varepsilon\). The elementary multiplier in (9) satisfies

\[
\boxed{\mathcal O_E(\psi)
\ge\left(\frac{\varepsilon}{p+\varepsilon}\right)^2
\|(1-P_{E,\varepsilon})u\|^2.}
\tag{11}
\]

For levels above \(E\), the ratio \((\lambda-E)/(1+\lambda)\) increases with \(\lambda\); for levels below \(E\), the denominator is at most \(p\). These facts prove (11) without a spectral-spacing assumption.

If \(d(E)=\operatorname{dist}(E,\sigma(H_D))>0\), (11) gives

\[
\mathcal O_E(\psi)
\ge\left(\frac{d(E)}{p+d(E)}\right)^2\|\psi\|_{L^2(\Omega)}^2.
\tag{12}
\]

This is an evaluated observation estimate, but its factor degenerates near the actual core Dirichlet levels. Dividing (4) by \(E-\lambda\) to recover the interior mass has exactly the same degeneration.

At a coincident level the complete family has the exact kernel

\[
\boxed{\mathcal O_E(\psi)=0
\quad\Longleftrightarrow\quad
\tau\psi=0
\quad\Longleftrightarrow\quad
u\in Z_E,}
\tag{13}
\]

where the last equivalence is within the physical solutions \((H-E)\psi=0\); set \(Z_E=0\) when \(E\) is outside the Dirichlet spectrum. The first equivalence is (7). For the last, a zero trace puts the smooth interior solution in the actual Dirichlet domain. Conversely every coefficient except \(P_Eu\) vanishes in (9), forcing the trace to vanish.

If \(E\notin\sigma(H_D)\), (13) would make \(u=0\), and physical elliptic unique continuation would give \(\psi=0\). Hence the mixed family is qualitatively injective on each physical point eigenspace away from the ball Dirichlet spectrum. At a coincident level, its possible invisible point space has dimension at most \(\dim Z_E\): restriction into \(Z_E\) is injective by the same unique continuation argument. No existence of a nonzero vector in this kernel is asserted.

## What the missing datum is

A hypothetical invisible physical eigenvector in (13) has zero value at the sphere, not zero Cauchy data. For \(E\ge90\), the accepted actual Rellich estimate gives

\[
\frac E2\|u\|^2
\le\left\|\left.\tfrac12\partial_n\psi\right|_\Sigma\right\|^2
\le\frac{3E}2\|u\|^2,
\qquad u\in Z_E.
\tag{14}
\]

Thus its normal derivative is nonzero if \(\psi\ne0\). The entire family (2) is nevertheless blind to it, because its pairing uses the boundary value only. The exterior field, if such a global point state exists, must retain that actual normal derivative with the opposite outward-normal sign. It has not been set to zero, placed in a discarded child component, or replaced by a product-cone boundary condition.

The accepted same-level overlap deficit is compatible with this obstruction. For a normalized nodal point vector at \(E\ge90\), it implies only

\[
\|\psi\|_{L^2(\Omega)}^2
\le1-2^{-80}(1+E)^{-2}.
\tag{15}
\]

The remaining mass can lie outside the unit ball. This does not force an off-level component of \(u\) in (11), or a nonzero trace in (13).

Likewise, the completed large-radius capture is a lower bound on physical volume mass in a much larger ball. Identity (9) does not convert that bound into a lower bound on the unit-sphere trace. Such a conversion would need an actual trace or full-Cauchy estimate on the captured eigenspace. The full family of mixed Dirichlet energies by itself supplies the exact trace observation (9) and the off-level estimate (11); it does not bypass the nodal case or produce a uniform high-energy matched inverse.
