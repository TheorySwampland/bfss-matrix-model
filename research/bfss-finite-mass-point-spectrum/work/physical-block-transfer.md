# Physical block transfer

The tenth-batch [projected equation](block-channel-equation.md) continues this form and Gauss transfer to an actual coupled charge equation. Its entire localization source is retained. The [weighted complement calculation](block-complement-moment.md) additionally controls intrinsic feedback without a radius moment of the retained coefficient.

## Result

The ordered binary fast line converts the first-root decomposition of an actual physical eigenvector into physical internal block states, with a controlled energy error. This closes the Gauss-constraint gap for that one-level decomposition. It does not identify internal eigenvalues or prove escape from the natural-scale core.

Combine [the complete root partition](root-partition.md), [actual fast-line capture](block-line-projection.md), and [the line connection bound](block-line-connection.md). For a normalized physical eigenvector

$$
h_N\Psi=\varepsilon\Psi,
\qquad 0\le\varepsilon\le b/(2N),
\tag{1}
$$

take the binary branch vectors with the measured off-block cutoff $t\le2$. Denote their exact flat slice representations by $u_\alpha(b,t)$, their total squared norm by $M$, and their total canonical block-diagonal form energy, including free relative centers, by $\mathcal S$. The cited comparison proves

$$
\mathcal S\le\varepsilon M+o(N^{-1}),
\qquad
M\ge\Pr_\Psi\{r\ge2R\}-o(1)
\tag{2}
$$

when $R\gg N^{23/2}$. Every branch has one axis ordering both children, gap at least $r/(16N^{3/2})$, and a selected real charge spinor perpendicular to that axis.

Let $\chi_\alpha(b)$ be the normalized even block-gauge-equivariant fast section, with the phase fixed by scalar-center homotopy as in the connection note. Define

$$
\eta_\alpha(b)
=\langle\chi_\alpha(b),u_\alpha(b,\cdot)\rangle_f,
\qquad
\widehat M=\sum_\alpha\|\eta_\alpha\|^2,
\qquad
\mathcal L=M-\widehat M.
\tag{3}
$$

The inner product contracts only the fast coordinate and fast fermion factor. Actual capture gives $\mathcal L=O(N^{7/2}/R)$ at the scale of (2), with constants depending on the fixed upper mass bound. In particular it tends to zero.

Each $\eta_\alpha$ satisfies the ordinary physical Gauss constraints of its two internal blocks. If $\widehat{\mathcal S}$ denotes the sum of their physical internal forms and their free center kinetic forms, then

$$
\boxed{
\sqrt{\widehat{\mathcal S}}
\le\sqrt{\mathcal S}
+\frac{CN^8}{R}\sqrt{\mathcal L}
+\frac{CN^{14}}{R}\sqrt{\widehat M}.
}
\tag{4}
$$

Consequently the sufficient, unoptimized scale

$$
\boxed{
R\gg N^{29/2}
\quad\Longrightarrow\quad
\widehat{\mathcal S}\le\varepsilon\widehat M+o(N^{-1}),
\qquad
\widehat M\ge\Pr_\Psi\{r\ge2R\}-o(1)
}
\tag{5}
$$

transfers both the retained norm and the mass-scale energy to genuine physical block states. The errors in (5) are additive for the original normalized state; dividing by a vanishing retained norm is not justified. The result applies to every rotation type and both original fermion parities. The fast section is even, so the surviving parity is carried by the slow factor.

## Gauge transformation

Fix one ordered binary branch, and write $K_0=U(n_1)\times U(n_2)$, with the common scalar subgroup acting trivially. The exact physical slice vector obeys

$$
u(gbg^{-1},\cdot)
=\bigl(U_s(g)\otimes U_f(g)\bigr)u(b,\cdot).
\tag{6}
$$

Here $U_f$ includes conjugation of the off-block bosonic coordinates. The positive slice density is gauge invariant, so (6) remains true after flattening the measure. The normalized section satisfies

$$
\chi(gbg^{-1})=U_f(g)\chi(b).
\tag{7}
$$

Taking the fast inner product in (6) yields

$$
\boxed{\eta(gbg^{-1})=U_s(g)\eta(b).}
\tag{8}
$$

There is no residual scalar character. The central torus fixes $b$ and the fast line is neutral. Thus (8) is exactly the physical constraint for the two internal blocks, not merely invariance of an internal reduced density matrix. For almost every fixed relative-center coordinate, $\eta$ lies in the tensor product of their physical Hilbert spaces and the center fermion module. Entanglement between the two internal factors is allowed.

## Charge identity

Let $d_s=9\dim\mathfrak k_0\le9N^2$, choose orthonormal real slow coordinates $b_\mu$, and denote their Clifford symbols by $c_{\beta\mu}$, so

$$
\{c_{\beta\mu},c_{\beta\nu}\}=\delta_{\mu\nu},
\qquad
D_{s,\beta}=-i\sum_\mu c_{\beta\mu}\partial_\mu+B_{s,\beta}(b).
\tag{9}
$$

The slow potential uses only slow fermions. Since $\chi$ is even, its injection $J\eta=\chi\eta$ commutes with the slow Clifford action in the graded tensor representation. Put

$$
P=JJ^*,
\quad Q=1-P,
\quad \xi_\mu=Q\partial_\mu\chi,
\quad A_\mu=-i\langle\chi,\partial_\mu\chi\rangle.
\tag{10}
$$

The covector $A$ is real. Differentiating $\eta=J^*u$ on the smooth branch core gives the exact identity

$$
\boxed{
D_{s,\beta}\eta
=J^*D_{s,\beta}u
-c_\beta(A)\eta
-i\sum_\mu c_{\beta\mu}\langle\xi_\mu,Qu\rangle_f.
}
\tag{11}
$$

In particular the normal derivative of the line multiplies the discarded component $Qu$. The Berry term remains on the retained coefficient. Omitting it would not give the ordinary canonical internal form.

## Derivative contraction

For a background with spectral gap at least $s$, put

$$
n=8\dim\mathfrak n\le8N^2,
\qquad B=\|b\|_{\rm HS},
\qquad \rho=1+B/s.
\tag{12}
$$

The connection calculation proves the directional estimates

$$
\|\partial_hP\|\le L_P|h|,
\qquad L_P=\frac{C\sqrt n\,\rho^3}{s},
\qquad
|A|\le L_A=\frac{Cn\rho^7}{s}.
\tag{13}
$$

These hold for the section in (7); it uses no fixed external reference radius. The homotopy sends $b$ to its scalar block centers in the ordering axis and keeps the gap open. Its Berry curvature integral gives the last bound in (13) as a covector bound, without an extra square root of the number of slow coordinates.

There is also no full slow-dimension factor in contracting the normal derivatives. Define $\Xi h=\sum_\mu h_\mu\xi_\mu$. For real $h$, $\Xi h=(\partial_hP)\chi$, so $\|\Xi h\|\le L_P|h|$. Its complexification has norm at most $\sqrt2L_P$. The Clifford row $C_\beta=(c_{\beta1},\ldots,c_{\beta d_s})$ has

$$
\|C_\beta\|^2
=\left\|\sum_\mu c_{\beta\mu}c_{\beta\mu}^*\right\|
=d_s/2.
\tag{14}
$$

Factoring the normal term in (11) through $\Xi^*$ and this row therefore gives

$$
\left\|\sum_\mu c_{\beta\mu}\langle\xi_\mu,Qu\rangle_f\right\|
\le\sqrt{d_s}\,L_P\|Qu\|,
\qquad
\|c_\beta(A)\|=|A|/\sqrt2.
\tag{15}
$$

The argument allows arbitrary entanglement with slow fermions. A scalar coefficientwise estimate would lose an unnecessary factor of $\sqrt{d_s}$.

On the support of $\eta$ or $u$, the original cutoff has $t\le2$ and $r\ge R$. For $R\ge4$, the identity $r^2=B^2+t^2$ implies $B\ge R/2$. The selected gap obeys $s\ge B/(16N^{3/2})$. Thus one may take

$$
\rho\le CN^{3/2},
\qquad
\sqrt{d_s}L_P\le CN^8/R,
\qquad
L_A\le CN^{14}/R.
\tag{16}
$$

Take the norm in the Hilbert direct sum over all branch labels and all sixteen spinors, with the $1/16$ average. The first term of (11) is bounded by $\sqrt{\mathcal S}$ because $J^*$ is contractive. Equations (15)--(16) bound the other two terms and prove (4). There is no count of branches or blocks in this estimate.

## Domain and energy

For a smooth multiplied branch vector, the fast contraction is smooth inside the ordered domain. Its slow support stays a positive distance from spectral collision on every bounded radial set. Extend it by zero to the full block-diagonal space. The branch cutoffs vanish before the selected gap closes, so this extension introduces no distributional boundary source.

For the actual form vector, approximate by the smooth multiplied branch core. Equation (11), with the uniform bounds (16), makes the contractions Cauchy in the canonical slow charge graph norm whenever the approximants are Cauchy in that norm. The already proved finite canonical slow form and the bounded contraction error yield the same conclusion by closure. Gauge-equivariant averaging of the approximants preserves (8). This establishes membership in the physical internal form domain, not merely a formal differentiated Gauss equation.

On that domain the canonical block charges have averaged square equal to the sum of the physical internal Hamiltonian forms and the free center kinetic form. Odd charges of different blocks anticommute. Thus the quantity on the left of (4) is precisely $\sqrt{\widehat{\mathcal S}}$ as stated.

At $R\gg N^{29/2}$, the last two terms of (4) are $o(N^{-1/2})$. Using (2) gives $\widehat{\mathcal S}\le\varepsilon M+o(N^{-1})$. Since $\varepsilon(M-\widehat M)=\varepsilon\mathcal L=o(N^{-1})$, this is the first assertion of (5). The second follows by subtracting the actual capture loss from the norm bound in (2).

## Spectral meaning

For any $\lambda>0$, let $H_{\rm int}$ be the sum of the two physical internal Hamiltonians in a branch. Nonnegativity gives the aggregate spectral estimate

$$
\sum_\alpha\left\|\mathbf1_{[\lambda,\infty)}(H_{{\rm int},\alpha})
\eta_\alpha\right\|^2
\le\frac{\widehat{\mathcal S}}{\lambda}.
\tag{17}
$$

This now refers to physical internal spectra. However, their continuous low-energy subspaces are present. Equation (17) does not turn $\eta_\alpha$ into internal eigenvectors, isolate threshold eigenvalues, or transfer the full eigenstate equation. A nonzero exterior norm, channel source control, and iteration or an alternative treatment of the remaining internal dynamics are still needed for the original point-spectrum problem.
