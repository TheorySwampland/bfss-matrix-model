# Core charge source certificate

Date: 2026-10-14. Batch: 040. Status: an interface-independent weighted bound for the actual charge source, and a pointwise scalar-width certificate through its odd-sector forced scattering response. No odd matching inverse or response norm is evaluated. The invisible-atom alternative remains open. The deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was read in full. Inputs are the actual scalar center in [core scalar conservative crossing](core-scalar-conservative-crossing.md), the exact charge identity and four admitted odd types in [core charge reciprocal width](core-charge-reciprocal-width.md), and the spatial spectral-filter bound in [narrow-window core conormal](narrow-window-core-conormal.md). The distant-interface propagation argument is not repeated.

## Weighted physical source

Let $a_h$ denote the normalized filtered core vector, $f_h=J_ha_h$ its zero extension, and

$$
g_{v,h}=Q_{v,h}f_h,
\qquad \|g_{v,h}\|^2=\lambda_h=\langle a_h,D_ha_h\rangle.
\tag{1}
$$

For a unit real spinor $v$, this is an actual compactly supported odd $L^2$ source. It need not belong to the charge domain itself. Put $\rho(X)=(1+|X|^2)^{1/2}$ and $\ell_h=1+h/w_h$. For every fixed $s\ge0$,

$$
\boxed{
\|\rho^s g_{v,h}\|\le C_s\ell_h^s.
}
\tag{2}
$$

The constant is independent of the interface radius and of the real unit spinor. For the actual window $w_h=Lh^{4/3}$ this becomes

$$
\|\rho^s g_{v,h}\|^2\le C_s h^{-2s/3}.
\tag{3}
$$

Here constants depend on the fixed profile, filter, and positive filtered-norm margin, as in the preceding construction. The effective source length $h/w_h$ arises from its energy resolution; it is not the matching-interface radius.

To prove (2), use the accepted spatial estimate for the actual smooth Dirichlet filter. Outside a fixed ball containing the original compact source, it gives for $k=0,1$

$$
\|\mathbf1_{|X|\ge r}D_h^ka_h\|
\le C_N(1+w_hr/h)^{-N}.
\tag{4}
$$

Inside that ball the spectral window bounds the corresponding unweighted norm. Summing over dyadic annuli, with $N>s$, therefore gives

$$
\|\rho^sD_h^ka_h\|\le C_s\ell_h^s,
\qquad k=0,1.
\tag{5}
$$

The sum can be continued past the interface, where the zero extension vanishes; consequently its constant does not depend on that interface.

The exact charge Leibniz rule is

$$
Q_{v,h}(\rho^sf_h)
=\rho^sg_{v,h}-ih\sigma_v(\nabla\rho^s)f_h,
\qquad \|\sigma_v(\xi)\|=|\xi|/\sqrt2.
\tag{6}
$$

The weighted vector is in the physical form domain. Since $a_h$ has zero Dirichlet trace, its physical IMS identity has no boundary source term:

$$
\|Q_{v,h}(\rho^sf_h)\|^2
=\operatorname{Re}\langle\rho^sa_h,\rho^sD_ha_h\rangle
+\frac{h^2}{2}\|\nabla\rho^s a_h\|^2.
\tag{7}
$$

Equations (5)–(7), together with $|\nabla\rho^s|\le C_s\rho^{\max(s-1,0)}$, imply (2). In particular no estimate of the separate quartic and fermion multipliers is needed: their cancellation is preserved by the actual charge square and the nonnegative physical form. No second charge is applied to $f_h$.

## Pointwise width bound

Let $F_h(z)=\lambda_h-z-\Sigma_h^{(1)}(z)$ be the recomputed scalar Feshbach function, and let $e_c$ be a scalar conservative center. The exact spectral identity proved in the companion note is

$$
\langle g_{v,h},(P_h-z)^{-1}g_{v,h}\rangle
=1+\frac z{F_h(z)}.
\tag{8}
$$

The charge source belongs to the four odd ordinary types explicitly listed there, all with third row greater than four. Thus the actual finite matching and reference construction applies to this odd reducing sum.

Suppose its full outgoing inverse obeys the actual weighted estimate

$$
\|R_{\mathrm{odd},h}^+(e_c)\|_{L^2_s\to L^2_{-s}}
\le C_{\mathrm{odd},s,h}(e_c)<\infty,
\qquad 1<s<5/4.
\tag{9}
$$

This first excludes a zero-width pole seen by the source. At a positive-width center, (8) gives imaginary part $e_c/\gamma_h(e_c)$. Cauchy–Schwarz in the weighted spaces and (3) yield

$$
\boxed{
\gamma_h(e_c)
\ge\frac{e_c}{C_{\mathrm{odd},s,h}(e_c)\|\rho^sg_{v,h}\|^2}
\ge\frac{c_s h^{2s/3}}{C_{\mathrm{odd},s,h}(e_c)}.
}
\tag{10}
$$

This supplies an explicit high-energy source factor, independent of the distant interface, in the pointwise certificate. It does not supply a value for the odd-sector inverse constant. The unchanged reference inverse alone is insufficient: the complete odd matching equation must be solved or bounded.

For example, the exact odd reference reconstruction gives the resolvent in the form

$$
R_{\mathrm{odd}}^+
=R_{0,\mathrm{odd}}^+P_0
+\Psi_{\mathrm{odd}}^+M_{\mathrm{odd}}^{-1}(\Psi_{\mathrm{odd}}^-)^*.
\tag{11}
$$

All maps here are from the actual fixed chart at $e_c$. Hence a sufficient bound for (9) is

$$
C_{\mathrm{odd},s,h}
\le C_{0,s,h}
+\|\Psi_{\mathrm{odd}}^+\|_{\mathbb C^n\to L^2_{-s}}
\|\Psi_{\mathrm{odd}}^-\|_{\mathbb C^n\to L^2_{-s}}
\|M_{\mathrm{odd}}^{-1}\|.
\tag{12}
$$

The reference and Poisson factors are known finite for the chosen chart. Their high-energy values and the final inverse norm are not evaluated here. A singular odd matching matrix must be treated through its actual kernel and source compatibility; it cannot be assigned the bound (12) by deleting a zero singular value.

## Forced-radiation computation

There is a more direct source-specific certificate, avoiding an operator bound for every odd source. Let $\mathcal A_{g_v}(e)$ be the actual flux-normalized outgoing amplitude for

$$
(P_h-e)u=g_{v,h}
\tag{13}
$$

in the admitted odd sum. The physical optical identity and (8) give, at a radiating scalar conservative center,

$$
\boxed{
\|\mathcal A_{g_v}(e_c)\|^2
=\frac{e_c}{\gamma_h(e_c)},
\qquad
\gamma_h(e_c)=\frac{e_c}{\|\mathcal A_{g_v}(e_c)\|^2}.
}
\tag{14}
$$

Thus the quantity to bound from above is radiation produced by a charge source with order-one $L^2$ norm, rather than a small difference of complete conormal terms. Small scalar width corresponds to a large actual forced response, so the conditioning problem remains visible.

The exact source assembly of the odd matching chart has the form

$$
M_{\mathrm{odd}}y=b_{g_v},
\qquad
\mathcal A_{g_v}=\mathcal A_{0,g_v}+T_{\mathrm{odd}}y.
\tag{15}
$$

Here $\mathcal A_{0,g_v}$ is the direct reference-field radiation. It must be retained. Every closed, threshold, and complementary field remains in the source vector, matrix, and reconstruction; the zero-padded channel convention applies at openings.

For exact source assembly, suppose an approximate solution $\widehat y$ has residual $r_y=M_{\mathrm{odd}}\widehat y-b_{g_v}$ and a certified lower bound $\sigma_{\min}(M_{\mathrm{odd}})\ge\sigma>0$. Then

$$
\|\mathcal A_{g_v}\|
\le\|\mathcal A_{0,g_v}+T_{\mathrm{odd}}\widehat y\|
+\|T_{\mathrm{odd}}\|\,\|r_y\|/\sigma.
\tag{16}
$$

Inserting this upper bound into (14) gives a rigorous lower width. Errors in the matrix, source, direct amplitude, or root location must also be certified if those inputs are approximated; (16) does not silently cover them. An upper bound $B$ for the exact amplitude gives the particularly simple certificate $\gamma_h(e_c)\ge e_c/B^2$.

## Atomic alternative

The companion note proves a qualitative strengthening specific to the full ordinary isotypic space used for the one-vector core. A full eigenvalue in $V_{(6,6,6,0)}\otimes\mathscr M$ has rotational carrier multiplicity greater than one. Removing one vector therefore leaves invisible eigenfields in the constrained background. Consequently every genuinely complete-background-regular scalar conservative center has strictly positive width. A zero-width center instead belongs to the invisible-atom branch, even though its scalar self-energy can remain continuous.

The precise carrier correction is essential. Equivariance of the squeezed-core preparation and the spectral filter gives $f_h=\xi\otimes b_h$ for a unit carrier vector $\xi$ and a unit multiplicity vector $b_h$, while

$$
P_h\big|_{\lambda_0}=I_{V_{\lambda_0}}\otimes P_{h,\mathrm{mult}}.
\tag{17}
$$

The exact background obtained by removing only $f_h$ splits as

$$
B_h^{(1)}
=\left(I_{\xi^\perp}\otimes P_{h,\mathrm{mult}}\right)
\oplus B_{h,\mathrm{mult},b_h},
\tag{18}
$$

where the last operator is the form restriction to $b_h^\perp$. The core coupling occupies only the last summand. Consequently the scalar coupling measure $\Omega_h$ and the scalar function $F_h$ are exactly unchanged if the carrier is factored out first, or if the entire carrier $V_{\lambda_0}\otimes b_h$ is removed instead. In the latter convention the core Feshbach function is $I_{V_{\lambda_0}}\otimes F_h$.

The other magnetic copies in (18) can therefore make the unfactored complete background singular without changing either scalar quantity. Strict positivity at unfactored-background-regular centers is bookkeeping about that convention; it does not exclude a zero-width zero of the continued scalar $F_h$. The width problem survives unchanged in the multiplicity space. Independently, the exact charge identity sends any core-visible even atom of weight $\alpha$ at $e>0$ to an odd-source atom of weight $e\alpha$. Thus a divergent odd response must be distinguished from the finite reciprocal response in (14).

The actual new quantitative information is the interface-independent source estimate (2)–(3), which turns an odd response bound into the pointwise lower bound (10), or into the direct flux certificate (14)–(16). This is an explicit high-energy source factor and an exact forced-radiation observable. It is not an unconditional lower bound for the actual width: no odd response or matching inverse has yet been bounded numerically or uniformly in energy. The invisible-atom branch and the size of the radiating width remain the unresolved stationary tasks.
