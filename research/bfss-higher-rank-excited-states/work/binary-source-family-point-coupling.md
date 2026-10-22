# Binary source family point coupling

Date: 2026-10-22. Batch: 075. Status: an exact analytic reduction for a local radial-speed family of the original physical contact preparation, with a finite jet criterion for its detected finite dimensional point component. A separate identity retains the complete binary Cook source and bounds the point projection of the regular binary detector. Neither result establishes visibility of every point state or a uniform point-observability constant.

The unit [ENTRY](../ENTRY.md) was read in full. The preparation is the one in [fixed-type crossing packet](fixed-type-crossing-packet.md), including its exact filters, endpoint rotation and physical reconstruction. The contact source and the binary detector remain distinct. No previous coefficient certificate was rerun.

## Result

Fix the original \(a_0>0\), a sufficiently large admissible radial speed \(\nu_0>0\), and one realization of all original cutoffs and operators. There is a real interval \(U\ni\nu_0\), within their existing strict margins, on which these choices remain fixed. For fixed \(h>0\), put

$$
b_{h,\nu}(r)=(\pi h)^{-1/4}
\exp\!\left(-\frac{(r-\nu)^2}{2h}\right)\zeta(r),
\qquad \nu\in U,
\tag{1}
$$

where \(\zeta\) is the original fixed annular momentum cutoff. There is one bounded, equivariant physical map

$$
\mathcal L_h:L^2(A,dr)\otimes V_\Lambda
\longrightarrow\mathscr H_{\Lambda,-},
\qquad \Lambda=(6,6,6,0),
\tag{2}
$$

with \(A\Subset(0,\infty)\) containing \(\operatorname{supp}\zeta\), such that the exact normalized contact multiplet is

$$
\boxed{
S_h(\nu)v
=\frac{\mathcal L_h(b_{h,\nu}\otimes v)}{n_h(\nu)},
\qquad S_h(\nu)^*S_h(\nu)=I_{V_\Lambda},
\qquad n_h(\nu)>0.
}
\tag{3}
$$

The raw numerator is entire in the complex variable \(\nu\). Its exact positive normalization and the normalized multiplet are real analytic on \(U\). For any physical vector \(\psi\), the exact extraction criterion is

$$
\boxed{
\langle\psi,S_h(\nu)v\rangle=0
\quad(\nu\in U,\ v\in V_\Lambda)
\quad\Longleftrightarrow\quad
\zeta(r)(\mathcal L_h^*\psi)(r)=0
\quad\text{for almost every }r.
}
\tag{4}
$$

In particular, (4) applies to an actual physical point eigenvector. It identifies its extracted component; it does not assert that this component is nonzero.

## Fixed operator

The parameter \(\nu\) is the shell center in equation (8) of [the contact preparation](fixed-type-crossing-packet.md#normalized-multiplicity), not the stationary spectral parameter \(E\). The spacing \(a_0\), parameter \(h\), angular coefficient \(T(\omega)\), tangential envelope, physical type and every source operator are fixed.

| Original factor | Independence of the shell center |
| --- | --- |
| Normal Fourier transform and \(\Omega_7^{-1/2}r^{-7/2}T(\omega)\) | They depend on \(h,a_0\) and the actual frame, not the center of the radial scalar coefficient. |
| Tangential envelope | The even \(R-R_0\) Gaussian, odd \(C\)-Hermite factor, width \(h^{2/3}\), and regular-chart cutoff remain the original ones. |
| Position, chart and momentum cutoff | Keep the original functions, including \(\zeta\), exactly fixed. Shrink \(U\) into their relevant margins. A momentum multiplier acts on its variable \(p\); it is not evaluated at \(p=\nu\). |
| Phase-space localization and retained projector | Keep every original fixed localization in its original place. The complete occupation projector, cluster enlargement and exact type/sign projector act on physical or reduced variables independently of \(\nu\). No projector is centered anew at each shell center. |
| Incoming endpoint transport | \(D_h(-\rho,0)\) is the exact block-diagonal propagator of the actual reduced local operator, with \(\rho=h^{5/16}\). Both the operator and the two times are fixed. A ray used to estimate this propagator is not its definition. |
| Endpoint rotation | \(T_\rho=e^{hS_\rho}\) uses the actual gaps and vertices and the original annular cutoff \(\vartheta_\rho\). Keep that cutoff fixed around \(r\asymp\nu_0\rho\). Nearby shell centers remain in its admissible annular interior. No gap or vertex is replaced by its value on a \(\nu\)-dependent ray. |
| Local occupation identification | \(U_{\mathrm{nf}}=\exp(hS_1^w+h^2S_2^w)\), with its original local cutoffs and complete fibers, is fixed. Its dependence on phase-space variables is not dependence on the shell-center parameter. |
| Energy filter and dressing | Keep \(\mathcal J_2=\chi(H)W_{\mathrm{dress}}\phi(B_{\mathrm{eff}})\), the extra inner filter, all complementary resolvents and their original fixed windows. The dressing \(W_{\mathrm{dress}}\) is distinct from the binary wave operator below. |
| Physical lift | Density, moving-frame identification, Spin(9) lift, Weyl extension and fixed normalization are the original ones. |

The fixed chart and momentum-cutoff convention precedes [the actual physical preparation](actual-radial-crossing-packet.md#physical-preparation). The endpoint is equation (37) of [the fixed-type construction](fixed-type-crossing-packet.md#endpoint). The filtered reconstruction and its exact noncommutative virtual correction are equations (4)–(9) of [second-order band dressing](second-order-band-dressing.md#result). The unchanged \(U_{\mathrm{nf}}\) and \(\mathcal J_2\) occur together in [complete contact higher-pair observation](complete-contact-higher-pair-observation.md#unchanged-physical-preparation).

These choices define an admissible local subfamily of the original preparation. The original energy, momentum and geometric conditions have strict margins at \(\nu_0\), and the center energy \(4a_0+\nu^2/2\) varies continuously. For the endpoint cutoff, keep the nearby centers in its original admissible annular interior. Their ratios stay bounded above and below uniformly in \(h\), and the original localization estimate \(r/\rho=\nu+o(1)\) uses that same cutoff. It need not be replaced by \(\vartheta(r/(\nu\rho))\).

Thus \(\mathcal L_h\) is the ordered composition of all actual original operations, retaining each filter and projector in its original position, on a general radial coefficient. Its nontrivial endpoint factors have the shorthand

$$
\mathcal J_2U_{\mathrm{nf}}T_\rho D_h(-\rho,0),
\tag{5}
$$

with the original inner filter, cutoffs and physical lift also included. The radial Fourier-angular insertion, envelope, lift and fixed scalar cutoffs are bounded. The endpoint and normal-form factors are unitary on their fixed localized realizations, and the actual reconstruction is energy filtered. Hence (2) is bounded; no unfiltered differential reconstruction is used.

This result concerns this fixed realization of the admissible family. Recentring a cutoff, changing an energy window or \(a_0\), or substituting parameter-dependent ray transport would leave an additional \(\nu\)-dependent factor. The fixed-\(\mathcal L_h\) argument would not apply to that different realization.

## Normalization

The original shell normalization is

$$
Z_h(\nu)=\|b_{h,\nu}\|_{L^2(dr)}^2,
\qquad a_{h,\nu}=Z_h(\nu)^{-1/2}b_{h,\nu}.
\tag{6}
$$

It is not the complete physical normalization \(n_h\). Equivariance and irreducibility give the exact scalar Gram

$$
\bigl[\mathcal L_h(b_{h,\nu}\otimes\cdot)\bigr]^*
\mathcal L_h(b_{h,\nu}\otimes\cdot)
=n_h(\nu)^2I_{V_\Lambda}.
\tag{7}
$$

The shell normalization, and any scalar renormalization after the fixed position cutoff, cancel with their corresponding final scalar when followed by the same linear source operations and exact physical normalization. Thus (3) is exact, not an \(O(h^N)\) replacement. If \(a_{h,\nu}\) is used instead, the remaining physical normalization is \(n_h(\nu)/\sqrt{Z_h(\nu)}\).

The reconstructed source is nonzero at \(\nu_0\). Its strict filter margins and reconstruction estimates persist on a smaller \(U\), giving a positive norm there for sufficiently small \(h\). The compact-annulus integral makes \(b_{h,\nu}\) entire as an \(L^2(A)\)-valued function. Equation (7) makes \(n_h^2\) real analytic; its positive square root is real analytic where it is nonzero. No holomorphic continuation of the positive norm itself is asserted.

## Analytic extraction

For fixed \(\psi\) and \(v\), apart from its nonzero normalization the overlap with (3) is

$$
(\pi h)^{-1/4}e^{-\nu^2/(2h)}
\int_A e^{r\nu/h}e^{-r^2/(2h)}\zeta(r)
\langle(\mathcal L_h^*\psi)(r),v\rangle\,dr.
\tag{8}
$$

This is an entire scalar Laplace transform of a compactly supported \(L^1\) function. Vanishing on \(U\) implies identical vanishing. Its derivatives give every polynomial moment of that function; polynomial density on the compact annulus then gives

$$
\zeta(r)\langle(\mathcal L_h^*\psi)(r),v\rangle=0
\quad\text{almost everywhere}.
\tag{9}
$$

Apply this to a basis of \(V_\Lambda\). The Gaussian weight is everywhere positive, proving the forward implication in (4). The converse follows directly from (8). This proves density for the actual scalar shell inside the specified physical map, without asserting that the adjoint extraction is injective on a physical eigenspace.

Let \(P_\lambda=\mathbf1_{\{\lambda\}}(H_h)\) in the physical sector, and put \(A_\zeta=\{r\in A:\zeta(r)\ne0\}\). Its detected component is

$$
\mathscr E_{\lambda,\mathrm{det}}
=\overline{\operatorname{span}}
\{P_\lambda S_h(\nu)v:\nu\in U,\ v\in V_\Lambda\}.
\tag{10}
$$

The same annihilator argument proves

$$
\boxed{
\mathscr E_{\lambda,\mathrm{det}}
=\overline{\operatorname{ran}
\bigl(P_\lambda\mathcal L_h
(\mathbf1_{A_\zeta}\otimes I_{V_\Lambda})\bigr)}.
}
\tag{11}
$$

The undetected point component is exactly

$$
\ker(H_h-\lambda)\cap
\ker\bigl[(\zeta\otimes I)\mathcal L_h^*\bigr].
\tag{12}
$$

Whether (12) is zero remains a physical extraction question.

## Finite point component

At any interior center \(\nu_*\in U\), the raw shell has the genuine derivatives

$$
\partial_\nu^m b_{h,\nu}\big|_{\nu=\nu_*}
=h^{-m/2}\operatorname{He}_m
\!\left(\frac{r-\nu_*}{\sqrt h}\right)b_{h,\nu_*}(r),
\tag{13}
$$

where \(\operatorname{He}_m\) is the probabilists' Hermite polynomial. Differentiating the physical source also differentiates \(n_h(\nu)^{-1}\). These terms are retained. Multiplication by this nonvanishing analytic scalar gives an invertible triangular relation between raw and normalized jets through every finite order.

Analyticity yields

$$
\boxed{
\mathscr E_{\lambda,\mathrm{det}}
=\overline{\operatorname{span}}
\{P_\lambda\partial_\nu^mS_h(\nu_*)v:
m\ge0,\ v\in V_\Lambda\}.
}
\tag{14}
$$

Indeed, a vector orthogonal to every jet has an analytic scalar overlap whose every derivative vanishes at \(\nu_*\), so it is orthogonal to (10). Conversely, a vector orthogonal to the family is orthogonal to every derivative.

If the point eigenspace under consideration is finite dimensional, some finite order \(m_*\) suffices. Define the actual jet map

$$
J_m:(V_\Lambda)^{m+1}\longrightarrow\ker(H_h-\lambda),
\qquad
J_m(v_0,\ldots,v_m)
=\sum_{j=0}^mP_\lambda\partial_\nu^jS_h(\nu_*)v_j.
\tag{15}
$$

For a sufficiently large finite \(m_*\), its Gram and smallest eigenvalue on the nonzero detected component are

$$
G_{\lambda,h,m_*}=J_{m_*}J_{m_*}^*,
\qquad
\kappa_{\lambda,h,m_*}
=\lambda_{\min}
\left(G_{\lambda,h,m_*}|_{\mathscr E_{\lambda,\mathrm{det}}}\right)>0.
\tag{16}
$$

Consequently

$$
\kappa_{\lambda,h,m_*}\|P_{\mathrm{det}}\psi\|^2
\le
\sum_{j=0}^{m_*}
\|[\partial_\nu^jS_h(\nu_*)]^*\psi\|^2,
\qquad \psi\in\ker(H_h-\lambda).
\tag{17}
$$

The finite order and the actual Gram in (16) are the remaining quantitative data. Analyticity supplies neither a bound for \(m_*\) by the dimension minus one nor a uniform lower bound for \(\kappa_{\lambda,h,m_*}\) as \(h\downarrow0\). The same statement applies to a fixed finite dimensional reducing subspace of an eigenspace after replacing \(P_\lambda\) by its projection.

For fixed \(h\), the scalar function

$$
p_\lambda(\nu)=\|P_\lambda S_h(\nu)v\|^2,
\qquad \|v\|=1,
\tag{18}
$$

is real analytic and independent of the unit column \(v\). It is either identically zero or has only discrete zeros in \(U\). The first case has not been excluded; positivity of (18) does not imply that all point multiplicities are detected.

## Symmetry

The exact type decomposition is

$$
\mathscr H_{\Lambda,-}\simeq V_\Lambda\otimes\mathscr M,
\qquad H_h=I_{V_\Lambda}\otimes H_{h,\mathscr M}.
\tag{19}
$$

Equivariance makes (2) an identity on \(V_\Lambda\) tensored with a radial map into \(\mathscr M\), after exchanging the input factors. In particular,

$$
S_h(\nu)^*P_\lambda S_h(\mu)
=k_{\lambda,h}(\nu,\mu)I_{V_\Lambda}.
\tag{20}
$$

Rotating a multiplet only changes its ordinary representation column. It adds no multiplicity vector. Likewise

$$
P_\lambda e^{-itH_h/h}S_h(\nu)
=e^{-it\lambda/h}P_\lambda S_h(\nu),
\qquad
P_\lambda f(H_h)S_h(\nu)
=f(\lambda)P_\lambda S_h(\nu).
\tag{21}
$$

Thus a rotation, time translation or scalar spectral filter cannot by itself remove (12). The radial variation changes an actual multiplicity vector, and (11)–(17) describe exactly how much it adds.

## Completed source

The regular binary detector is a separate preparation. Keep its original seed \(f_5\), column \(d_0=J_0^{(5)}(0)f_5\), complete four-history coefficient \(\alpha_5\), wave operator \(W_h\), and physical filter \(\chi_0\):

$$
e_{0,5}=\chi_0(H_h)(W_h\alpha_5-d_0)
=\frac ih\int_0^\infty e^{itH_h/h}F_0(t)\,dt,
\qquad F_0(t)=\chi_0(H_h)\mathcal F^\sharp(t).
\tag{22}
$$

The actual integrable source of [completed-source real boundary](binary-completed-source-real-boundary.md#same-physical-source) is

$$
\mathcal F^\sharp(t)=G(t)+(F_4(t)-W_h)b_4(t),
\qquad \|F_0(t)\|\le Ch^6(1+t)^{-3}.
\tag{23}
$$

It retains every history, source cutoff, physical collar and terminal term. Since the constructed binary channel is absolutely continuous, \(P_\lambda W_h=0\). Projecting the complete norm-convergent integral gives

$$
\boxed{
\int_0^\infty e^{it\lambda/h}P_\lambda F_0(t)\,dt
=ih\,\chi_0(\lambda)P_\lambda d_0,
\qquad
P_\lambda e_{0,5}=-\chi_0(\lambda)P_\lambda d_0.
}
\tag{24}
$$

Only \(-\chi_0(H_h)W_hb_4(t)\) vanishes under \(P_\lambda\) separately at each time. In particular \(P_\lambda F_4(t)b_4(t)\) and every part of \(P_\lambda G(t)\) remain. Their oscillatory sum is the right side of (24), not an asserted zero. On the plateau of \(\chi_0\), the original error gives

$$
\|P_\lambda d_0\|\le Ch^5.
\tag{25}
$$

The bridge interval \(I_0\) of [original error accuracy](binary-original-error-accuracy.md#unchanged-comparison) has the stronger existing estimate, with the unchanged seed and normalization:

$$
R_h=\zeta_0(H_h)(W_h\alpha_9-d_0),
\qquad \zeta_0=1\text{ on }I_0,
\qquad \|R_h\|\le Ch^8.
\tag{26}
$$

Therefore every actual point eigenvalue \(\lambda\in I_0\) satisfies

$$
\boxed{
P_\lambda d_0=-P_\lambda R_h,
\qquad \|P_\lambda d_0\|\le Ch^8.
}
\tag{27}
$$

The total point projection restricted to \(I_0\) obeys the same bound. Uniformity over a compact parameter family requires uniform control of its actual captured-seed seminorms and strict comparison margins. These statements neither discard atoms nor infer exact zero. Independent normalization must retain the original common scalar, as in the cited error-accuracy identity.

Equations (24)–(27) concern \(d_0\), not the contact source \(S_h(\nu)v\). Its known nonzero absolutely continuous observation is compatible with a point component. No fifth- or ninth-order detector comparison has been substituted for that source.

## Scope

The new family result is (4), its range form (11), and the genuine finite jet consequence (14)–(17), with all original source factors accounted for. The complete Cook identity (24) evaluates the retained source sum at the prepared binary endpoint. The detector bound (27) follows from the existing physical bridge and supplies no observability lower bound.

Point-spectrum coverage still requires the kernel (12) to vanish, with a useful quantitative version of (16) if uniform control is needed. Neither the ordinary-type orbit, one bright outgoing column nor analyticity of the radial shell supplies that assertion.
