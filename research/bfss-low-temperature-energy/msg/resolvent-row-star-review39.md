# Resolvent row star review

## Verdict

The complete [physical star proof](resolvent-row-star39.md), including its five numbered displays, direct row table, auxiliary traces, and continuity statement, passes this independent review. No correction is required. The counterexample uses actual traceless Hermitian physical coordinates and disproves \(C_a\le4N\); it does not settle whether some larger uniform constant below six exists.

## Direct row check

For Hermitian \(a,b,c,X\), cyclicity gives the coefficient identity

\[
\operatorname{Tr}b\bigl([c,[X,a]]+[X,[c,a]]\bigr)
=\operatorname{Tr}c\bigl([[X,a],b]-[a,[X,b]]\bigr).
\]

The matrix on the right is Hermitian and traceless. Jacobi identifies it with \((DA-2AD)b\), so Parseval in any Hermitian orthonormal color basis gives source (1) with its stated factor two. No eigenoperator identity or estimate involving \(J,Z,E\) is needed.

The specified \(a\) is traceless and has Hilbert--Schmidt norm one. On the center-to-leaf sector, its adjoint squares to \(\delta^2=(n+1)/n\); it annihilates the entire block diagonal sector. The physical coordinates \(X_l\) are intentionally unnormalized matrix sums, so no extra factor \(1/\sqrt2\) belongs in their inertia. The vectors \(S_l,T_l\), by contrast, are correctly normalized color-basis vectors.

The direct inertia formula in source (3) gives the following complete decomposition:

| Sector | Dimension | Inertia eigenvalue | Direct row value |
| --- | ---: | ---: | ---: |
| Radial line | \(1\) | \(2(n+1)\) | \(8\delta^2(n+1)\) |
| Traceless leaf block | \(n^2-1\) | \(2\) | \(8\delta^2\) |
| Real center-to-leaf sector | \(n\) | \(n-1\) | \(\delta^2(n+3)\) |
| Imaginary center-to-leaf sector | \(n\) | \(n+3\) | \(\delta^2(n-1)\) |

The dimensions sum to \((n+1)^2-1\), and every inertia eigenvalue is positive for \(n\ge2\). Each \(D_l\) maps the block diagonal sector into the center-to-leaf sector and conversely. Hence a block diagonal eigenvector has row norm \(4\delta^2\langle b,\mathcal I b\rangle\). A center-to-leaf eigenvector has row norm \(\langle Ab,\mathcal I Ab\rangle\), because \(AD_lb=0\). Since \(A\) exchanges the real and imaginary sectors, this proves every row entry directly, including all multiplicities.

## Rational value and physical scope

Summing the direct table reproduces both formulas in source (4). At \(n=7\), the block diagonal sector contributes \(80/3\), while the two center-to-leaf sectors contribute \(40/11\) and \(24/13\). Thus

\[
C_a=\frac{80}{3}+\frac{40}{11}+\frac{24}{13}
=\frac{13792}{429}
=32+\frac{64}{429}.
\]

This calculation uses the original row itself. The auxiliary values \(\operatorname{Tr}_{\rm ad}A^2=16\), \(J=96/143\), \(Z=784/143\), and \(E=5212/429\) agree independently with the same sector decomposition. In the full matrix-unit space, the scalar identity is annihilated by every \(D_lA-2AD_l\), so its contribution to the weighted row trace is exactly zero despite its zero inertia eigenvalue.

The \(N=8\) example uses seven physical matrices, with the other two zero, and therefore respects the original nine-coordinate restriction. The inertia eigenvalue sixteen is simple and separated from the remaining eigenvalues two, six, and ten. Its normalized Hermitian eigenvector can consequently be continued locally under small physical perturbations. Writing the row as the trace of \((\mathcal I+\lambda_a)^{-1}\sum_I(D_IA-2AD_I)^*(D_IA-2AD_I)\) proves continuity without choosing continuous bases in the degenerate complementary eigenspaces. The strict violation persists in an open neighborhood containing configurations with all nine coordinates nonzero.

The restriction \(n\le9\), the value \(C_a/N=1273/308\) at \(n=9\), and the stated unresolved weaker bound all have the correct scope. No unrestricted large-\(n\) conclusion or downstream Hardy or Gibbs result follows from this counterexample.

## Provenance freeze

The appended source verification paragraph was freshly read. This provenance-only delta leaves the reviewed mathematics unchanged. The final source SHA-256 was independently recomputed and accepted as `0db4d38780f0ee29098acc6ca8cd5fab8eca378fd9677c74e3885775e7b02aa1`; the full-source PASS above applies to that final source.
