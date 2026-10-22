# SU(3) filtered fast generator image

Date: 2026-10-22. Batch: 074. Status: the complete geometric generator acts boundedly on the actual supported fast component of a fixed smooth spectral filter, for both the original child and the unchanged penalty reference. This closes one actual term in a proposed comparison of the geometric and recursively projected conjugates. It proves no positive-boundary dyadic growth rate. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Actual bounded image

Let \(H=H_3=q^2\), \(h=H+C_3C_3^*\), and \(\rho=\langle X_3\rangle\). Let

$$
G=\frac12(V\cdot p+p\cdot V)
\tag{1}
$$

be the self-adjoint generator of the actual complete balanced coordinate flow. Its established coefficients satisfy \(|V(X)|\le C\rho\) and \(|\operatorname{div}V(X)|\le C\).

Keep the genuine full-fast projection \(Q_{\mathrm f}\) and the supported cutoff \(\kappa\) of [filtered fast bootstrap](su3-filtered-fast-bootstrap.md). In particular the cutoff commutes with that projection, vanishes before the artificial boundary, and retains the original fixed inner collar. The projection is formed before any finite positive child restriction. Write \(r=\langle x\rangle\); the supported output has \(\rho\asymp r\).

For either \(k=H\) or \(k=h\), and every fixed real \(\chi\in C_c^\infty\), the cited bootstrap gives

$$
g=Q_{\mathrm f}\kappa\chi(k)f,
\qquad
\|r^{3/2}g\|+\|r g\|_{D(q)}\le C_\chi\|f\|.
\tag{2}
$$

The assertion for \(h\) retains all original rows of \(C_3\), its finite probe, and its complete child space. Its proof uses the physical charge graph, not a new supersymmetry of \(h\).

Then

$$
\boxed{
Q_{\mathrm f}\kappa\chi(k)\mathscr H\subset D(G),
\qquad
GQ_{\mathrm f}\kappa\chi(k)\in\mathcal B(\mathscr H).
}
\tag{3}
$$

To prove this, localize \(g\) with a smooth dyadic center partition \(\beta_R\), whose derivative has size \(O(R^{-1})\), and put \(g_R=\beta_Rg\). On its physical support \(\rho\asymp R\). The actual Hamiltonian has nonnegative bosonic quartic potential and a fermionic term bounded below by \(-C\rho\). Its ordinary local kinetic estimate is therefore

$$
\|\nabla g_R\|^2
\le C\bigl(\|qg_R\|^2+R\|g_R\|^2\bigr).
\tag{4}
$$

Equation (4) is used only on this annulus; no global unweighted kinetic coercivity by \(H+1\) is assumed. The coefficient bounds in (1) give

$$
\|Gg_R\|
\le C\bigl(R\|qg_R\|+R^{3/2}\|g_R\|\bigr).
\tag{5}
$$

The scalar product rule for \(q\), bounded overlap and (2) bound the sum of squares of the right side. The commutator \([G,\beta_R]=-iV\cdot\nabla\beta_R\) is uniformly bounded and has the same annular support. Thus

$$
\boxed{
\|Gg\|\le C\bigl(\|r g\|_{D(q)}+\|r^{3/2}g\|\bigr).
}
\tag{6}
$$

This also proves the operator-domain assertion. Radial cutoffs approximate \(g\) and its displayed differential image in the \(G\) graph, because their commutator is uniformly bounded on an escaping annulus. Local smooth-core approximation, followed by physical gauge averaging, gives the domain of the complete-flow realization of \(G\). The supported fast extension introduces no artificial boundary distribution.

An additional original physical scalar multiplier \(\mu\) after this fast component is harmless when \(\mu\) and its first physical derivative are bounded:

$$
G\mu g=\mu Gg-i(V\cdot\nabla\mu)g,
\qquad
\|G\mu g\|\le C_\mu\bigl(\|Gg\|+\|\rho g\|\bigr).
\tag{7}
$$

Both terms are bounded by (2). This keeps the literal order \(\mu Q_{\mathrm f}\kappa\chi(k)\); it does not commute an arbitrary physical multiplier through \(Q_{\mathrm f}\).

## Remaining conjugate comparison

The established homogeneous conjugate for the original child is

$$
A_{\mathrm{hom}}
=F(H)P_0\Bigl(\sum_aL_a^*a_aL_a\Bigr)P_0F(H),
\qquad P_0=1-\Pi_0(H).
\tag{8}
$$

Its raw channel generator is projected through the original fast extractions. The operator \(G\) in (1) acts on the complete physical fast space. Equation (3) controls the latter action on the supported filtered complement. It does not identify the remaining retained compression \(J^*GJ\) with the center dilation plus the actual complete child generator \(a_a\). That comparison still has to retain the intrinsic section connection, the common physical frame transitions, the original cutoff placement, and the child spectral-insertion terms. No bounded identity \(A_{\mathrm{hom}}-F(H)GF(H)=d\) is asserted here.

The separate higher mixed estimate is also not supplied by (3). With the actual first charge current
\[
i[q,A_{\mathrm{hom}}]
=F(H)(q+qRq)F(H),\qquad R\in\mathcal B,
\]
an iteration of the proved first mixed Hardy estimate produces the literal placement

$$
\rho^{-1}F(H)q\,R\,F(H)q^{-1}P_0.
\tag{9}
$$

The inverse charge in (9) is on the original ground complement. Boundedness of \(R\) and the established relative Hölder current estimate do not themselves bound (9). In particular the new zero inverse \(h^{-1}Q_h\rho^{-2}\) is an identity-source estimate, and is not a bound for \(h^{-1}A^2\rho^{-2}\).

On a positive energy shell, the exact normalization is

$$
(h-\lambda z)^{-2}
=\lambda^{-2}(h/\lambda-z)^{-2}.
\tag{10}
$$

The 069 ordinary \(C^3(G)\) statement does not supply uniform relative higher-current constants for the normalized operator in (10). Equation (3) is the actual closed result of this route in this batch; neither a positive-boundary estimate with growth exponent below \(1/2\) nor a fractional Hölder exponent above \(1/2\) has been proved.
