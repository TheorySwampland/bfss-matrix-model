# Binary determinant flat connection

Date: 2026-10-23. Batch: 093. The [entry](../ENTRY.md) was reread in full and the current status inspected. This note proves that the complete quadratic fast fermion determinant has exactly zero Berry connection in the established positive-overlap binary frame. It strengthens the order-$m^{-4}$ bound in [the center-linear calculation](binary-center-linear-coefficient.md) and removes its possible cubic-child center Berry term. The proof uses the actual finite Dirac matrix; it does not infer a cancellation from supersymmetry or from an effective action.

## Fast determinant

In the oriented complex off-block representation write

$$
\mathcal D(C,B)
=\sum_{i=1}^9\Gamma_i\otimes
\left(R_{c,i}I_2+\sum_{a=1}^3B_i^a q_a\right),
\qquad
R_c=\sqrt{3/2}\,C,
\qquad q_a=\sigma_a/\sqrt2.
\tag{1}
$$

The $16\times16$ Euclidean gamma matrices are real symmetric. The one-particle space is $\mathbb C^{16}\otimes\mathbb C^2$, of complex dimension thirty-two. In the binary cone the Dirac matrix is invertible with sixteen negative eigenvalues. Its filled fast ground is the determinant line

$$
\ell(C,B)=\Lambda^{16}\operatorname{Ran}\mathbf1_{(-\infty,0)}(\mathcal D(C,B))
\subset\Lambda^{16}\mathbb C^{32}.
\tag{2}
$$

The neutral Clifford fiber remains unrestricted and is tensored with this line as its identity.

Choose a fixed nearby scalar-center reference $C_*$ and a unit vector $\Omega_*$ in $\ell(C_*,0)$. On a patch where its overlap with the current line does not vanish, define

$$
\Omega_*(C,B)=
\frac{P_{\ell(C,B)}\Omega_*}
{\|P_{\ell(C,B)}\Omega_*\|}.
\tag{3}
$$

This is the positive-overlap section. The patch can be chosen inside the same gapped angular and child cone used in the binary construction. The denominator is then uniformly separated from zero on each fixed smaller patch.

## Antiunitary on a coordinate variation

Fix any one real center or child coordinate and vary it along a small line segment. All Dirac matrices on that segment involve spatial vectors in the span of

$$
R_{c,*},\quad R_c,\quad B^1,\quad B^2,\quad B^3,
\quad u,
\tag{4}
$$

where $u$ is the varied spatial coordinate direction. This span has dimension at most six. Since space has dimension nine, there is a unit vector $n$ perpendicular to the entire span. Put $U_n=\Gamma_n\otimes I_2$. It is real orthogonal, $U_n^2=I$, and

$$
U_n\mathcal D(C(t),B(t))U_n^{-1}
=-\mathcal D(C(t),B(t)),
\qquad
U_n\mathcal D(C_*,0)U_n^{-1}=-\mathcal D(C_*,0).
\tag{5}
$$

The same $n$ works throughout the chosen coordinate segment. It need not be chosen smoothly as a function of all base coordinates.

Let $\star$ be the antilinear Hermitian Hodge operator on the middle exterior power $\Lambda^{16}\mathbb C^{32}$, with a fixed unit volume form. For any sixteen-dimensional subspace $V$, it sends its determinant line to $\Lambda^{16}V^\perp$. Since $16(32-16)$ is even, $\star^2=I$. Also $U_n$ has sixteen negative and sixteen positive eigenvalues, so $\det U_n=1$ and its exterior lift commutes with $\star$. Hence

$$
\mathcal J_n=(\Lambda^{16}U_n)\star,
\qquad \mathcal J_n^2=I
\tag{6}
$$

is an antiunitary involution. Hodge conjugation sends the filled negative determinant to the positive determinant, while (5) sends it back to the negative determinant. Therefore $\mathcal J_n$ preserves every line in (2) along the segment, and also the reference line.

Multiply $\mathcal J_n$ by a constant phase so that it fixes the chosen $\Omega_*$. This preserves its antiunitary involution property. Its commutation with the line projections now implies

$$
\mathcal J_n\Omega_*(C(t),B(t))
=\Omega_*(C(t),B(t)).
\tag{7}
$$

The derivative of (7) is fixed by the same antiunitary. Thus the pairing of the section with its derivative is real. Normalization makes that pairing purely imaginary. It must vanish. Since each coordinate variation admits this construction,

$$
\boxed{
\langle\Omega_*(C,B),\partial_{C_i}\Omega_*(C,B)\rangle=0,
\qquad
\langle\Omega_*(C,B),\partial_{B_i^a}\Omega_*(C,B)\rangle=0.
}
\tag{8}
$$

This is an exact finite-dimensional result throughout the stated patch, not a truncation of the $B/m$ expansion. In particular its Berry curvature is zero. The argument uses all sixteen occupied complex modes and makes no choice of a neutral fermion state.

## Moving scalar reference

The binary frame is usually specified by positive overlap with the scalar fast ground $\Omega_0(C)$ at the current center, rather than the fixed reference in (3). Choose $\Omega_0(C)$ itself by positive overlap with $\Omega_*$. For a fixed $(C,B)$, a single $n$ perpendicular to $R_{c,*},R_c,B^1,B^2,B^3$ gives an involution fixing both $\Omega_0(C)$ and the section in (3). Their mutual overlap is consequently real.

That overlap is positive at $B=0$ and stays nonzero on the chosen patch. It is therefore positive everywhere on a smaller connected patch. Projecting $\Omega_0(C)$ onto $\ell(C,B)$ selects exactly the same unit vector as (3). Thus (8) holds in the actual moving positive-overlap frame, rather than only in a newly chosen phase convention.

The bosonic quadratic vacuum is real and normalized. Its ordinary derivative pairing vanishes, and its orthogonal normal-frame connection has zero Gaussian expectation. Combining it with (8) gives zero Berry one-form for the complete quadratic fast vacuum in this frame. The physical fast cutoff and its positive normalization preserve these statements.

## Consequence for order four

The previous antiunitary child-sign argument excluded a quadratic-child center Berry covector and allowed a remainder $O_K(m^{-4})$. Equation (8) removes that entire determinant remainder: no cubic-child term $B^3p_C/m^4$, or any higher term, comes from this quadratic fast determinant line.

This does not make the interacting retained-band connection zero. The first Yukawa dressing acts on the neutral Clifford factor, and its normalized return can create a matrix connection at order $m^{-4}$. The physical gauge-spin term and its second graph also occur at that order. Those contributions are not determinant-line phases and are not covered by (6)–(8). The exact scalar determinant result isolates them as the remaining center-linear Clifford calculation.

Nor does vanishing Berry connection compute the scalar Born–Huang, density, or virtual multiplication terms. It removes one concrete previously allowed source, retains the other physical sources, and supplies no long-time or spectral conclusion. No accepted coefficient calculation was rerun. The new deduction awaits independent review.
