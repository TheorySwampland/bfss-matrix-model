# Invisible charge partner and boundary capture

## Result

The invisible Dirichlet residue is an ordinary orthogonal projection onto normalized sixteen-charge partners. Its small eigenvalue denominator disappears in this representation. These partners have an exact common boundary source, escape every radius $o(R)$, and would have to concentrate in a much thinner layer of width $O(\log R/\sqrt R)$ to cancel the evanescent inward cost at the required precision.

Let $H_R^D$ be the complete physical Hamiltonian on $B_R=\{|X|<R\}$ with zero Dirichlet trace. For an orthonormal eigenbasis of the invisible cluster from [visible pole observation](binary-visible-pole-observation.md), write

$$
H_R^D\phi_j^R=\lambda_j(R)\phi_j^R,
\qquad
\Psi_j^R=\frac{\mathscr D_R\phi_j^R}{\sqrt{\lambda_j(R)}},
\qquad
\mathscr D_R=\left(\frac{Q_\alpha}{4}\right)_{\alpha=1}^{16}.
\tag{1}
$$

The vectors $\Psi_j^R$ are orthonormal in the full sixteen-row physical $L^2$ space. For the actual collar lift $E_R$ and source $g_R=H_2E_R$,

$$
\boxed{
\sum_{j=1}^{m_{\mathrm{inv}}}
\frac{|\langle\phi_j^R,g_R\rangle|^2}{\lambda_j(R)}
=\|\Pi_R^{\mathrm{inv},Q}\mathscr D E_R\|^2,
}
\tag{2}
$$

where $\Pi_R^{\mathrm{inv},Q}$ is the orthogonal projection onto their span. This is an exact bounded projection identity, including the open-channel component of $E_R$.

If the total matching cost is $o(R^{-5/2})$, there must be a unit vector $v_R$ in this partner span whose full row polarization approaches the normalized inward charge packet. In particular, for every sufficiently large fixed $b$,

$$
\boxed{
\left\|\mathbf1_{\{r<R-b(\log R)/\sqrt R\}}v_R\right\|^2
=O(R^{-3/2}).
}
\tag{3}
$$

The argument does not establish or exclude this capture. The permitted boundary-layer concentration is compatible with the positive fast energy and its decaying inward profile. Thus the partner formulation specifies an actual geometric capture requirement without replacing it by separate flat numerator and denominator estimates.

## Closed operator and natural domain

At fixed $R$, regard

$$
\mathscr D_R:
H^1_0(B_R;\mathcal F_2)_{\mathrm{phys}}
\longrightarrow
L^2(B_R;\mathcal F_2^{\oplus16})_{\mathrm{phys}}
\tag{4}
$$

as a closed operator on the scalar physical $L^2$ space. Its graph norm is equivalent to the ordinary $H^1$ norm on the bounded ball. The matrix coefficients are bounded there, and the principal symbol is elliptic. The zero-Dirichlet spectral gap makes its range closed.

Its adjoint is the maximal row operator

$$
\mathscr D_R^*V=\frac14\sum_{\alpha=1}^{16}Q_\alpha V_\alpha,
\qquad
D(\mathscr D_R^*)
=\{V\in L^2:\mathscr D_R^*V\in L^2
\text{ distributionally in }B_R\}.
\tag{5}
$$

There is no boundary restriction in (5), since every test vector in (4) has zero trace. The ordinary and partner operators are

$$
\begin{aligned}
\mathscr D_R^*\mathscr D_R&=H_R^D,\\
H_R^+&=\mathscr D_R\mathscr D_R^*,\\
D(H_R^+)&=
\{V\in D(\mathscr D_R^*):
\mathscr D_R^*V\in H^1_0(B_R)_{\mathrm{phys}}\}.
\end{aligned}
\tag{6}
$$

Both products are self-adjoint and nonnegative. The partner operator has the additional zero subspace $\ker\mathscr D_R^*$; the positive eigenvectors in (1) lie in $\operatorname{Ran}\mathscr D_R$.

The definitions give, exactly,

$$
\boxed{
\langle\Psi_i^R,\Psi_j^R\rangle=\delta_{ij},
\qquad
\mathscr D_R^*\Psi_j^R=\sqrt{\lambda_j(R)}\,\phi_j^R,
\qquad
H_R^+\Psi_j^R=\lambda_j(R)\Psi_j^R.
}
\tag{7}
$$

No global charge-domain claim is made for a zero extension of $\Psi_j^R$. Its boundary source is displayed below.

## Common normal boundary source

Suppress $j,R$ temporarily, let $\nu$ be the outward unit normal, and set $n=\partial_\nu\phi$. Because $\phi$ has zero boundary trace, all its tangential derivatives vanish there. Define

$$
(\mathsf A_\nu z)_\alpha
=-\frac{i}{4}a_\alpha(\nu)z,
\qquad
\mathsf A_\nu^*\mathsf A_\nu=\frac12I.
\tag{8}
$$

Then every positive partner in (7) obeys

$$
\boxed{
\operatorname{tr}\Psi=\mathsf A_\nu\frac{n}{\sqrt\lambda},
\qquad
\operatorname{tr}(\mathscr D_R^*\Psi)=0.
}
\tag{9}
$$

The first condition is a property of these positive range modes. It is not imposed on arbitrary elements of $\ker\mathscr D_R^*$.

Let $\widetilde\phi$ be the zero extension of $\phi$ and put $u_\alpha=Q_\alpha\widetilde\phi/\sqrt\lambda$. The zero trace makes $\widetilde\phi$ an ordinary global charge-domain vector, so $u_\alpha$ is an $L^2$ vector. The distributional Hamiltonian identity is

$$
H_2\widetilde\phi
=\lambda\widetilde\phi+\frac12n\,\delta_{\Sigma_R}.
\tag{10}
$$

Its sign and coefficient follow from $\Delta\widetilde\phi=\mathbf1_{B_R}\Delta\phi-n\delta_{\Sigma_R}$ and the original kinetic coefficient $-1/2$. The matrix potential introduces no boundary distribution.

The ball is gauge invariant. Its normal is orthogonal to every gauge orbit, so a radial zero extension preserves the distributional Gauss law. The gauge term in the supercharge anticommutator therefore vanishes on $\widetilde\phi$. Equivalently, the normal symbols satisfy $\{a_\alpha(\nu),a_\beta(\nu)\}=\delta_{\alpha\beta}I$. Consequently the entire charge system has the shared boundary source

$$
\boxed{
\begin{aligned}
Q_\alpha u_\alpha
&=\sqrt\lambda\,\widetilde\phi
+\frac{n}{2\sqrt\lambda}\delta_{\Sigma_R},\\
Q_\beta u_\alpha+Q_\alpha u_\beta
&=2\delta_{\alpha\beta}
\left(
\sqrt\lambda\,\widetilde\phi
+\frac{n}{2\sqrt\lambda}\delta_{\Sigma_R}
\right).
\end{aligned}}
\tag{11}
$$

The first line is independent of $\alpha$. This is the exact missing global charge-domain term, rather than an error suppressed by the small eigenvalue.

For an actual smooth collar lift $E$ with trace $f$ and $g=H_2E$, pairing (11) with $E$ gives

$$
\boxed{
\langle\Psi,\mathscr D E\rangle
=\frac{\langle\phi,g\rangle}{\sqrt\lambda}
=\sqrt\lambda\,\langle\phi,E\rangle
+\frac1{2\sqrt\lambda}\langle n,f\rangle_{\Sigma_R}.
}
\tag{12}
$$

The first equality also follows directly by integration by parts with the zero-trace first factor. Thus the same normalized physical boundary source produces the intrinsic normal residue and the partner projection in (2).

## Quantitative escape

Each individual row $u_{j,\alpha}=Q_\alpha\phi_j^R/\sqrt{\lambda_j(R)}$, zero extended, has unit norm and is orthogonal to the entire global zero kernel:

$$
\|u_{j,\alpha}\|=1,\qquad
P_0u_{j,\alpha}=0,
\qquad
P_0=\mathbf1_{\{0\}}(H_2).
\tag{13}
$$

Indeed every fixed charge has the same zero-Dirichlet square, and $\langle\Omega,Q_\alpha\widetilde\phi_j^R\rangle =\langle Q_\alpha\Omega,\widetilde\phi_j^R\rangle=0$ for $\Omega\in\ker H_2$.

For a nonempty invisible cluster, the statement is uniform over its partner span. For coefficients $\sum_j|c_j|^2=1$, put

$$
u_\alpha=\sum_jc_j
\frac{Q_\alpha\phi_j^R}{\sqrt{\lambda_j(R)}}.
\tag{14}
$$

The rows belonging to a fixed $\alpha$ are orthonormal, so $\|u_\alpha\|=1$. Inside the ball,

$$
Q_\alpha u_\alpha
=\sum_jc_j\sqrt{\lambda_j(R)}\,\phi_j^R,
\qquad
\|Q_\alpha u_\alpha\|_{L^2(B_R)}
\le\sqrt{\lambda_{\max,\mathrm{inv}}(R)}.
\tag{15}
$$

Choose $\chi_R$ equal to one on $r<R/2$, supported in $r<3R/4$, and with derivative $O(R^{-1})$. Apply the accepted [weighted reduced Hardy estimate](binary-improved-threshold-inverse.md), equation (2), to $(1-P_0)\chi_Ru_\alpha$. For $1\le s<7/2$, (15) and the scalar charge commutator give

$$
\|\langle r\rangle^{-s}(1-P_0)\chi_Ru_\alpha\|
\le C_s\left(
\sqrt{\lambda_{\max,\mathrm{inv}}(R)}+R^{-s}
\right).
\tag{16}
$$

Here the first term uses $\langle r\rangle^{1-s}\le1$, and the cutoff term lies at $r\asymp R$. Orthogonality in (13) and the endpoint full-kernel tail from [visible pole observation](binary-visible-pole-observation.md) also give

$$
\|P_0\chi_Ru_\alpha\|
=\|P_0(1-\chi_R)u_\alpha\|
\le CR^{-9/2}.
\tag{17}
$$

Thus for $1\le L\le R/2$,

$$
\boxed{
\|\mathbf1_{\{r<L\}}u_\alpha\|
\le C_s\langle L\rangle^s
\left(
\sqrt{\lambda_{\max,\mathrm{inv}}(R)}+R^{-s}
\right),
\qquad1\le s<\frac72 .
}
\tag{18}
$$

The invisible eigenvalues are smaller than every inverse power. Summing the sixteen row estimates with their factor $1/4$ therefore proves, uniformly for every unit $v_R$ in the invisible partner span,

$$
\boxed{
\|\mathbf1_{\{r<L\}}v_R\|
\le C_s(\langle L\rangle/R)^s
\quad(1\le L\le R/2)
}
\tag{19}
$$

for all sufficiently large $R$. In particular every radius $L_R=o(R)$ captures vanishing partner mass. There is no division by a local tail norm in this proof. A zero extension is cut off strictly inside the ball before the weighted Hardy estimate is used, so the distribution in (11) is never omitted.

## Exact capture ratio

Let $\Pi_R^Q$ project onto the closed range of $\mathscr D_R$. Let $\Pi_R^{c,Q}=\Pi_R^Q-\Pi_R^{\mathrm{inv},Q}$ be the orthogonal complementary charge-partner projection. The exact interior Poisson construction gives

$$
\begin{aligned}
\mathcal B_{\mathrm{int},R}[f_R]
&=\|(1-\Pi_R^Q)\mathscr D E_R\|^2,\\
\|\Pi_R^{c,Q}\mathscr D E_R\|^2
&=O(R^{-1}),\\
\mathcal C_R^{\mathrm{inv}}
&:=\|(1-\Pi_R^{c,Q})\mathscr D E_R\|^2
=(k+o(1))\sqrt R.
\end{aligned}
\tag{20}
$$

The second line is exactly the visible-pole and complementary-spectrum estimate already proved in [visible pole observation](binary-visible-pole-observation.md). It includes the actual open-channel source and introduces no projection of the physical forcing onto a frozen fast level.

Define the two normalized charge packets

$$
e_R=\frac{\mathscr D E_R}{q[E_R]^{1/2}},
\qquad
p_R=\frac{(1-\Pi_R^{c,Q})\mathscr D E_R}
{(\mathcal C_R^{\mathrm{inv}})^{1/2}}.
\tag{21}
$$

Then

$$
\boxed{
\frac{\mathcal B_{\mathrm{int},R}[f_R]}
{\mathcal C_R^{\mathrm{inv}}}
=1-\|\Pi_R^{\mathrm{inv},Q}p_R\|^2,
\qquad
\|p_R-e_R\|=O(R^{-3/4}).
}
\tag{22}
$$

The first identity is exact. The second uses the $O(R^{-1})$ complementary energy divided by $q[E_R]\asymp\sqrt R$.

If $\mathcal B_{\mathrm{int},R}[f_R]=o(R^{-5/2})$, the projection in (22) has norm tending to one. Its normalized image

$$
v_R=
\frac{\Pi_R^{\mathrm{inv},Q}p_R}
{\|\Pi_R^{\mathrm{inv},Q}p_R\|}
\tag{23}
$$

satisfies

$$
\boxed{
\|v_R-p_R\|^2
=2\left(1-\sqrt{
1-\frac{\mathcal B_{\mathrm{int},R}[f_R]}
{\mathcal C_R^{\mathrm{inv}}}}\right)
=o(R^{-3}),
\qquad
\|v_R-e_R\|=O(R^{-3/4}).
}
\tag{24}
$$

For the ungated analytic datum from the previous note, the exterior boundary cost is flat. Small total matching cost consequently imposes the same condition. If the invisible subspace is empty, the projection in (22) is zero and this cancellation cannot occur.

## Required thin boundary layer

The actual collar construction has a definite leading normalized charge profile. With $d=R-r$ and $\lambda=2\sqrt2$, its radial probability density is

$$
2k\sqrt R\,e^{-2k\sqrt R\,d},
\qquad k=\sqrt{2\lambda}.
\tag{25}
$$

Its fermionic row polarization is the complete column proportional to $(c_\alpha v_0/4)_\alpha$, where $v_0$ is the common positive-fast vacuum of the evanescent phase. The leading physical fast level is $\widehat H_{\mathrm f}=\lambda$. No single charge row is substituted for this vector.

More precisely, let $\mathfrak e_R$ denote that normalized leading profile, with the same physical coordinate, density and fast scaling. The explicit inward lift in [the boundary-pole construction](binary-evanescent-boundary-pole.md) gives

$$
\|e_R-\mathfrak e_R\|=O(R^{-3/2}).
\tag{26}
$$

On the layer $d=O(R^{-1/2})$, its first complete correction has relative order $R^{-3/2}$ in the charge graph. The bounded open component has amplitude $R^{-3/2}$ across the width-one collar; its cutoff charge norm is $O(R^{-3/2})$, which becomes $O(R^{-7/4})$ after normalization by $q[E_R]^{1/2}\asymp R^{1/4}$. The exact remaining trace correction and the ungated analytic perturbation are smaller. These facts retain, rather than discard, the nonzero open component.

Equations (24)–(26) imply, for $1\le L\ll\sqrt R$,

$$
\boxed{
\|\mathbf1_{\{d>L/\sqrt R\}}v_R\|^2
\le C e^{-2kL}+O(R^{-3/2}).
}
\tag{27}
$$

Taking $L=b\log R$ with $2kb>3/2$ proves (3). Thus a matching invisible residue would have to select a normalized partner with nearly all its mass and its specified sixteen-row polarization in a layer of width $O(\log R/\sqrt R)$.

The macroscopic escape bound (19) is consistent with this necessary concentration. It does not supply a gap from the inward packet. The positive fast energy permits precisely a radial decay length of order $R^{-1/2}$, so the boundary-layer condition is not by itself a contradiction.

## Single-mode flux bridge

The partner also gives an exact interpretation of the intrinsic boundary residue. For one normalized mode and a unit boundary datum $f$, (8)–(9) imply

$$
\boxed{
\frac{|\langle n,f\rangle|^2}{4\lambda}
=|\langle\operatorname{tr}\Psi,\mathsf A_\nu f\rangle|^2
\le\frac12\|\operatorname{tr}\Psi\|^2,
\qquad
\|\operatorname{tr}\Psi\|^2
=\frac{\|n\|^2}{2\lambda}.
}
\tag{28}
$$

Along a differentiable Dirichlet eigenbranch, the Hadamard identity $\lambda'(R)=-\|n\|^2/2$ identifies the last quantity with $-(\log\lambda)'$. The full cluster shape and determinant identity is developed in [invisible pole flux](binary-invisible-pole-flux.md). Thus the flux norm measures the boundary trace of an actual normalized charge state, rather than an unspecified ratio of flat quantities.

## Remaining capture question

The exact invisible residue is now a bounded projection of the full physical charge packet onto genuine partner eigenvectors, with their natural domain and common boundary source displayed. Weighted Hardy forces these partners away from submacroscopic radii. Matching at $o(R^{-5/2})$ would require the much stronger thin-layer concentration in (27), including the common Clifford polarization.

No estimate here separates that partner subspace from the actual inward packet. The nonzero open feedback remains in the source and in the exact projection coefficient. Deciding this capture, or the equivalent intrinsic flux residue, remains necessary for amplitude injectivity. No exact additional zero mode or finite-mass point-spectrum conclusion is claimed.

## Provenance

The own-unit entry was read in full for batch 85. This focused route derived the closed partner operator, the shared distributional boundary source and the quantitative capture condition. The route lead supplied the weighted-Hardy sharpening and coordinated it with the flux identity. The preceding physical Dirichlet cluster, visible-pole bound and actual collar construction were accepted unchanged; no independent broad review was undertaken. Only this unit and temporary resources were used; no forum, other research unit or AGENTS2.md was consulted. The Markdown style skill is applied. This is new forward exploration pending independent review; no old note, shared metadata or commit is changed by this route.
