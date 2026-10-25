# Binary threshold momentum extraction

Date: 2026-10-25. Batch: 107. The [entry](../ENTRY.md) was read fully, together with the current arbitrary-data extraction task. At a retained child threshold, the bounded-momentum localization of an actual parent eigenstate extraction has center kinetic residual $O(R^{-2})$. The proof uses the weak exterior-column source and a local Caccioppoli estimate after momentum smoothing; it assumes no derivatives of the extracted field. It retains the full finite-window potential coupling and the complete physical defect source. The resulting momentum estimate reaches every scale $v_R\gg R^{-1}$, improving the scale $R^{-1/2}$ supplied by an $O(R^{-1})$ energy-shell residual. It does not exclude the remaining threshold scale $|p_C|\asymp R^{-1}$. These deductions await independent review.

## Actual extraction and threshold block

Use the [positive exterior column](binary-positive-exterior-column.md), denoted here by $I_R$, with finite reference

$$
h_R=T_C+E_P+a_R(C)M_P,
\qquad T_C=-\frac12\Delta_C,
\qquad E_P=H_2|_P,
\qquad M_P=P\mathcal MP.
\tag{1}
$$

The column is isometric on its exterior coefficient space. Its complete defect $D_R=H_{\rm phys}I_R-I_Rh_R$ obeys, for tests supported in $r=|C|>R$,

$$
\|D_Rg\|
\le C\sum_{|\mu|\le J}\|r^{-\gamma}p_C^\mu g\|,
\qquad \gamma>5.
\tag{2}
$$

Let $H_{\rm phys}\psi=\lambda\psi$ and set $f=I_R^*\psi$. Thus $\|f\|\le\|\psi\|$. The actual weak equation is

$$
(h_R-\lambda)f=\sigma,
\qquad
\langle\sigma,g\rangle=-\langle\psi,D_Rg\rangle,
\tag{3}
$$

with the pairing interpreted consistently with the Hilbert-space inner product. No regularity of $f$ beyond $L^2$ is assumed. In particular $\sigma$ need not initially be an $L^2$ vector.

Fix one complete eigenspace $P_e\le P$ of $E_P$, including every degeneracy and Clifford component, and put $f_e=P_ef$ and $\varepsilon=\lambda-e$. Then

$$
(T_C-\varepsilon)f_e
=\sigma_e-a_RP_e\mathcal MPf,
\qquad \sigma_e=P_e\sigma.
\tag{4}
$$

The second term contains every point-window component of $f$, not only $f_e$. The source $\sigma_e$ still pairs the parent eigenvector with the full physical defect, including all complementary child and fast output.

## Two strict padding gaps

Choose compact annular cutoffs $0\le\eta,\chi,\zeta\le1$, with $\chi$ and $\zeta$ radial, such that

$$
\eta\prec\chi\prec\zeta,
\qquad
\operatorname{supp}\zeta\Subset\{1<|C|<B_0\},
\tag{5}
$$

where $B_0>1$ is fixed and $u\prec v$ means that $v=1$ on a fixed open neighborhood of $\operatorname{supp}u$. These are two strict padding gaps; $B_0$ may be chosen to contain any fixed annular aperture. Write $\eta_R(C)=\eta(C/R)$, and similarly for $\chi_R,\zeta_R$. All tests remain inside the actual exterior $r>R$. Let $\theta\in C_c^\infty(\mathbb R^9_p)$ be a fixed bounded-momentum cutoff, with $|\theta|\le1$, and define

$$
h=\theta(p_C)\zeta_R f_e,
\qquad g_R=\theta(p_C)\eta_Rf_e.
\tag{6}
$$

The extraction is extended by zero only after multiplication by the interior cutoff. Both fields in (6) are smooth in the center variable, with every ordinary derivative in $L^2$, because the Fourier multiplier has compact momentum support. This regularization does not assert derivatives of $f_e$ itself.

The weak source estimate (2) gives directly by duality

$$
\|\theta(p_C)\zeta_R\sigma_e\|
\le C_\theta R^{-\gamma}\|\psi\|.
\tag{7}
$$

Indeed its adjoint test is $\zeta_R\overline\theta(p_C)u$, which is smooth and compactly supported in the allowed exterior. Every derivative in (2) is bounded on that test by $C_{J,\theta}\|u\|$, while $r^{-\gamma}\le CR^{-\gamma}$ on its support. The same argument applies with $\eta_R$.

On $\operatorname{supp}\zeta_R$, the actual coefficient satisfies $a_R=O(R^{-5})$. Therefore

$$
\|\theta(p_C)\zeta_Ra_RP_e\mathcal MPf\|
\le CR^{-5}\|\psi\|.
\tag{8}
$$

The remaining cutoff term is locally rapid:

$$
\|\chi_R\theta(p_C)[T_C,\zeta_R]f_e\|
\le C_N R^{-N}\|\psi\|
\quad\hbox{for every }N.
\tag{9}
$$

To justify (9) without differentiating $f_e$, integrate the derivative in $[T_C,\zeta_R]=-\nabla\zeta_R\cdot\nabla-(\Delta\zeta_R)/2$ onto the Schwartz kernel of $\theta(p_C)$ and the cutoff coefficient. The two padding supports are separated by a fixed multiple of $R$. The kernel and its derivatives then give arbitrary decay by the Schur bound.

Combining (4) and (7)–(9) yields the actual local equation estimate

$$
\|\chi_R(T_C-\varepsilon)h\|
\le C\bigl(R^{-5}+R^{-\gamma}+R^{-N}\bigr)\|\psi\|.
\tag{10}
$$

## Threshold Caccioppoli estimate

Assume first $\lambda=e$, and more generally allow the threshold strip $|\varepsilon|\le cR^{-2}$ with fixed $c$. Since $h$ is smooth, the compact test $\chi_R^2h$ is legitimate in its local equation. Exact integration by parts gives

$$
\frac12\|\nabla(\chi_Rh)\|^2
=\operatorname{Re}\langle\chi_R^2h,T_Ch\rangle
+\frac12\|\nabla\chi_R\,h\|^2.
\tag{11}
$$

Here $\|h\|\le\|\psi\|$. Equation (10), the bound on $\varepsilon$ and $\nabla\chi_R=O(R^{-1})$ imply

$$
\boxed{
\|\nabla(\chi_Rh)\|
\le C_cR^{-1}\|\psi\|.
}
\tag{12}
$$

In particular this bounds $\nabla h$ on a neighborhood of $\operatorname{supp}\eta_R$, where $\chi_R=1$. The potential term (8) and defect term (7) have been paid; neither was set to zero by taking the threshold.

To recover the ordering in $g_R$, retain the exact identity

$$
\theta(p_C)[T_C,\eta_R]f_e
=[T_C,\eta_R]h
+[\theta(p_C),[T_C,\eta_R]]\zeta_Rf_e.
\tag{13}
$$

It holds because $\zeta_R=1$ near the entire support of $\eta_R$ and its derivatives. The first term is $O(R^{-2})\|\psi\|$ by (12). For the second term,

$$
\|[\theta(p_C),[T_C,\eta_R]]\|_{L^2\to L^2}
\le C_\theta\left(\|\nabla^2\eta_R\|_\infty
+\|\nabla^3\eta_R\|_\infty\right)
\le C R^{-2}.
\tag{14}
$$

For example, $[\theta,\partial_j\eta_R]\partial_j$ is bounded by integrating its input derivative onto the kernel; the coefficient difference costs $|C-C'|\|\nabla^2\eta_R\|_\infty$. This proves (14) with no input derivative assumption. The Laplacian term gives the third-derivative bound displayed there.

Apply (4) with $\eta_R$ and use (7), (8), (13) and (14). The improved energy shell is

$$
\boxed{
\|(T_C-\varepsilon)g_R\|
\le C_cR^{-2}\|\psi\|,
\qquad |\lambda-e|\le cR^{-2}.
}
\tag{15}
$$

Consequently $\|T_Cg_R\|\le C_cR^{-2}\|\psi\|$ in the same strip, and $\|p_Cg_R\|\le C_cR^{-1}\|\psi\|$. This is a quantitative threshold improvement for the actual extraction, rather than a bound on a newly prepared packet.

## Mesoscopic momentum consequence

The spectral calculus of $T_C=|p_C|^2/2$ now gives, for every $v>0$,

$$
\boxed{
\|\mathbf1_{\{|p_C|\ge v\}}g_R\|
\le C_c(Rv)^{-2}\|\psi\|.
}
\tag{16}
$$

In particular $v_R=R^{-\beta}$ is allowed for every fixed $0\le\beta<1$, with bound $C_cR^{-2(1-\beta)}\|\psi\|$. The estimate is uniform in the full multiplicity of the fixed threshold block; its constants may depend on that fixed child window.

The opposite very-low-momentum bound follows from the compact annular input in (6). Its Fourier transform is bounded by $\|\eta_Rf_e\|_1\le CR^{9/2}\|\psi\|$, so

$$
\|\mathbf1_{\{|p_C|\le v\}}g_R\|
\le C(Rv)^{9/2}\|\psi\|.
\tag{17}
$$

Thus, for fixed $0<\epsilon<1$, the parts outside $R^{-1-\epsilon}\le|p_C|\le R^{-1+\epsilon}$ have norms at most $CR^{-9\epsilon/2}\|\psi\|$ and $C_cR^{-2\epsilon}\|\psi\|$, respectively. The scale $|p_C|\asymp R^{-1}$ itself is not controlled by a vanishing bound. These estimates retain every threshold channel and do not turn its possible zero-velocity component into an outgoing nonzero-velocity aperture or an exclusion of parent point spectrum.

## Local harmonic replacement

At the exact threshold $\lambda=e$, the unresolved coefficient also has an actual local harmonic description. Choose one fixed smooth concentric annulus $\mathcal A$ whose interior contains $\operatorname{supp}\eta$ and whose closure lies in the plateau $\chi=1$, and put $\mathcal A_R=R\mathcal A$. Equation (10) gives

$$
\|T_Ch\|_{L^2(\mathcal A_R)}
\le CR^{-5}\|\psi\|.
\tag{18}
$$

Let $T_{\mathcal A_R}^{\rm D}$ be the ordinary Dirichlet realization of $-\Delta_C/2$ on this annulus, acting on the full finite threshold fiber. Define

$$
h_R^{\rm harm}
=h|_{\mathcal A_R}
-(T_{\mathcal A_R}^{\rm D})^{-1}
\bigl(T_Ch|_{\mathcal A_R}\bigr).
$$

The smoothed field $h$ has a well-defined boundary trace. The inverse term has zero trace, so $h_R^{\rm harm}$ has exactly that actual trace on both annular boundaries and satisfies $T_Ch_R^{\rm harm}=0$ in the annulus. Scaling the fixed Dirichlet inverse gives

$$
\boxed{
\|h-h_R^{\rm harm}\|_{L^2(\mathcal A_R)}
\le CR^{-3}\|\psi\|,
\qquad
\|\nabla_C(h-h_R^{\rm harm})\|_{L^2(\mathcal A_R)}
\le CR^{-4}\|\psi\|.
}
\tag{19}
$$

The right side of (18) still contains the complete force coupling from (8) and the physical defect source from (7). The replacement fixes no angular harmonic, decay branch or relation between its two boundary traces. It identifies the remaining inverse-radius-scale profile locally; matching it through the compact core or across other physical channels remains unproved.
