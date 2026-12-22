# Forty-second research batch

## Outcome

Physics Atlas #70 remains unresolved. The actual global low packet now admits a simultaneous potential–Yukawa resolution whose number of channels grows with rank while its total image energy stays at mass order. Mixed charge transport is smaller than the radial scale on an interior core, and a separate homogeneous-Yukawa identity gives a small Clifford-valued kinetic observable. The binary calculation closes both direct vacuum-derivative responses with the complete moving inverse. The forest calculation closes the favorable stopped/free angular-current reduction on the actual coefficient range.

The full [entry](../ENTRY.md) was reread, and the preceding publication is classified as substantive progress. The target is still strictly increasing ranks and exact positive eigenvalues

$$
\varepsilon_j\in\sigma_{\mathrm p}(h_{N_j})\cap(0,\infty),
\qquad 2N_j\varepsilon_j\longrightarrow\mu^2\in(0,\infty).
$$

The canonical physical domain, every Spin(9) type and both fermion parities remain in scope. The new derivations await independent review. None constructs an exact positive atom or proves global massive-window exclusion.

## Growing joint mass resolution

Use $d=N^2-1$, $h=d^{-1}$, $s=\sqrt{d/N}$, $\delta=(Nd)^{-1/2}$, $V=s^2v$, $f=F/\sqrt{Nd}$ and the normalized Hamiltonian $L$. Let $\Pi_\eta=\mathbf1_{[0,\eta]}(L)$ for $\eta\le E_0$. The [resolution theorem](../work/core-mass-scale-resolution.md) first extends all fixed potential moments, the weighted scalar-force bound and the mixed-polynomial image theorem to compact radial observation $\chi$ of the actual global packet. In particular,

$$
\begin{aligned}
\|L^{1/2}\chi p(V,f)\Pi_\eta\|^2
&\le C_{p,\chi,E_0}(\eta+h^{7/4}),\\
\|\chi p(V,f)(f+2x^3V)\Pi_\eta\|
&\le C_{p,\chi,E_0}(\eta+h^{7/4})^{1/4}.
\end{aligned}
$$

The proof uses actual compact spectral observations and the universal compact force theorem. It includes zero and continuous spectrum; it never replaces a localized global vector by a low Dirichlet eigenvector.

For odd $K=2m+1$, introduce the real finite Fourier frame

$$
F_j^K(z)=\frac1K\sum_{\ell=-m}^m e^{i\ell(z-2\pi j/K)}.
$$

For fixed phases and scales $Z=z_0+\theta f$, $W=w_0+\kappa V$, set

$$
G_{jk}=\chi F_j^{K_f}(Z)F_k^{K_V}(W).
$$

Pointwise functional calculus and discrete Fourier orthogonality give the exact physical norm decomposition

$$
\boxed{\sum_{j,k}G_{jk}^2=\chi^2I.}
$$

Parseval controls the full derivative column. In the summed matrix connection, symmetry of the frequencies cancels the first-order term; the remaining column is bounded by $CK_f^2\delta/x$. Scalar-potential and cutoff cross terms cancel exactly. Consequently

$$
\boxed{
\sup_{\substack{u\in\operatorname{Ran}\Pi_\eta\\\|u\|=1}}
\sum_{j,k}q_L[G_{jk}u]
\le\eta\|\chi\Pi_\eta\|^2
+C\left[h^2+K_f^2(h^2+h\delta)+K_V^2h^2(s^2\eta+s)\right].
}
$$

At the mass cutoff $\varepsilon=b/(dN^{4/3})\asymp h^{5/3}$, the total error is $o(\varepsilon)$ when $K_f,K_V=o(N^{1/12})$. It has no extra multiplicative channel count. The entire output row therefore has squared tail above $A\varepsilon$ at most $A^{-1}(\|\chi\Pi_\varepsilon\|^2+o(1))$.

The channels also resolve the two spectral labels: their summed tail outside circular widths $a_f,a_V$ is at most $C[(K_fa_f)^{-1}+(K_Va_V)^{-1}]\|\chi u\|^2$. For example, odd $K_f,K_V$ of order $N^{1/24}$ and widths $N^{-1/48}$ give shrinking joint observations, total energy error $O(\varepsilon N^{-1/12})$ and label tail $O(N^{-1/48})$. Fixed phases place the bounded relevant ranges inside one period; larger-potential aliases are exponentially suppressed by the actual observation theorem. This does not count the angular states in one observed band or assert exact invariance of the original mass interval.

## Interior mixed charge transport

The [mixed transport theorem](../work/core-centered-transport.md) keeps the full physical charge and radial drift,

$$
Q_\alpha=-iC_\alpha q_\alpha,\qquad
q_\alpha=h\partial_x-K_\alpha,\qquad
K_\alpha=x^{-1}a_\alpha+x^2b_\alpha.
$$

Put $r_\eta=\eta+h^{7/4}$ and $\tau_\eta=\eta+\sqrt{hr_\eta}$. On every fixed interior annulus $J$, for the true full Dirichlet packet or compact observation of the actual global packet,

$$
\boxed{
\|\mathbf1_Jh\partial_xq_\beta\Pi_\eta\|
+\|\mathbf1_JK_\alpha q_\beta\Pi_\eta\|
+\|\mathbf1_Jq_\alpha q_\beta\Pi_\eta\|
\le C\tau_\eta.
}
$$

The physical images $Q_\beta\Pi_\eta$ have the corresponding derivative and left-drift bounds. Compact localization permits the exact physical identity $\|Q_\alpha Q_\beta w\|=\|Lw\|$ without imposing a false boundary condition on a charge image. Weighted force control bounds the potential weights of that image, and the common square $K_\alpha^2+hK_\alpha'$ compares unequal labels.

At mass energy, $\tau_\varepsilon=O(h^{4/3})=o(h)$. Thus the radial derivative and every left-drift image of $\delta K_\alpha\Pi_\varepsilon$ are now $o(h)$. The exact centered relation isolates what remains:

$$
\boxed{
\mathbf1_J\delta b_\alpha\Pi_\eta
=-\mathbf1_J\frac1{3hx}\delta K_\alpha\overline K\Pi_\eta
+O(\tau_\eta/h).
}
$$

Separate centered-potential smallness at mass energy is equivalent to the remaining product $\mathbf1_J\delta K_\alpha\overline K\Pi_\varepsilon=o(h)$; the error displayed above is $O(h^{1/3})$. This product has the centered drift on the other side of the mean image and is not bounded by the new left-image estimate. The full potential-charge transport array also retains its common diagonal source and antisymmetric differential part. Boundary control and a coupled angular count remain missing.

## Homogeneous Yukawa kinetic constraint

The [potential-frame calculation](../work/core-potential-frame-frequency.md) uses the actual homogeneous multiplier $\Phi(y)=xf(\omega)=\delta\mathcal J(A(y))$, where $A(y)=\sum_i\operatorname{ad}_{y_i}\otimes\gamma^i$. It studies the Clifford-valued first-order observable

$$
\mathscr P_{A,\alpha}=h\sum_j c(AE_je_\alpha)\partial_j.
$$

The exact commutator $\delta^{-1}[Q_\alpha,\Phi]$ retains this derivative, its cubic fermion anomaly and the scalar-force coefficient. The symmetric Spin(9) Fierz identity reduces the anomaly to a color Dirac operator; the complete color Casimir controls its norm. A bounded-frequency estimate for cubic fermion conjugation then controls the second commutator. Pairing the exact physical double-commutator identity gives, for every physical form vector supported in a fixed compact region, with $n=\|u\|$ and $e=q_L[u]\le E_0n^2$,

$$
\boxed{
\|\mathscr P_{A,\alpha}u\|^2
\le C_{\rho,E_0}\left[s^{-1}n^2+\sqrt{Ne}\,n\right].
}
$$

In particular, energy $e\le C_0h n^2$ implies $\|\mathscr P_{A,\alpha}u\|\le Cs^{-1/2}n=O(N^{-1/4})n$. The true Dirichlet low packet and compactly localized global packet both qualify at mass energy. This constrains the actual Clifford contraction. An ordinary scalar curl-energy inequality does not follow without controlling the remaining vector-field commutators and fermion terms.

The sole new external algebraic input is the symmetric Fierz identity in [Buividovich, Hanada and Schäfer, arXiv:1810.03378, Appendix E, equation (89)](https://arxiv.org/html/1810.03378#A5). No dynamical approximation or spectral conclusion from that paper is used.

## Complete binary derivative response

Here $d\asymp N^{5/6}$ denotes separation, $M=N-1$ and $t=\sqrt{NM}/d$. The [slow-denominator calculation](../work/binary-slow-contraction.md) preserves the complete moving inverse and ordered finite Schur row $GW_\chi$. On the stated natural compact child data,

$$
\boxed{
\|GW_\chi r_{\rm der}\|\le CN^{-7/12},
\qquad
\|GW_\chi r_{\rm lap}\|\le CN^{-5/6},
}
$$

where $r_{\rm der}=-i\sum_hD_hp_hu$ and $r_{\rm lap}=-Q(\Delta_bJ)u/2$.

Use the exact positive comparison $\Lambda_r=\widehat s^2+2r(c)$ with the actual center distance and the same saturation completion as the fast coefficients. This changes no pre-existing moving inverse. The full slow Clifford commutator $[\Lambda_r,\theta_{q\mu}]$ is a multiplication operator; its derivative terms cancel while its actual Yukawa/Gauss and Berry-curvature content remains. A nonlocal child-coordinate moment of $\Lambda_r^{-1}$ and a connected color contraction close the leading numerator.

The genuine off-axis defect is $T=(E^2-2r)\Pi_2$. It vanishes at scalar children for every center. Its connected retained row and the exact commutation of $T$ through $R^2$ control the remaining energy term. The proof retains the derivative of $r$, slow graph factors, cutoff order and both finite Schur corrections. The full vacuum Laplacian is bounded by tracing the actual two- and four-excitation Hessian and retaining its Berry term. No small $\widehat su$ premise or second slow derivative is added.

The remaining physical column consists of $\mathcal F_b\Omega$, the ordered orbit anticommutator $\frac12\sum_A\{L_A,M_A\}(\Omega u)$, $V_c\Omega$, and the odd $(Y_z+\sum_AS_AL_A)\Omega u$ with its Schur corrections. Their combined response, compact-child probability and a simultaneous charge lift remain unproved.

## Actual stopped and free current

The [principal-current theorem](../work/stopped-free-principal-current.md) retains the original first-cut scalar, actual extraction maps, copied discard, suffix, gates, collars and coefficient vectors. Its auxiliary Gaussian smoothing preserves a Glaeser bound without an inverse smoothing-width factor. The full-position principal form factors through a bounded Clifford multiplier. At a block-diagonal input, gauge invariance removes its fast slots; the actual even fast section therefore intertwines it there. Its remaining transport error is controlled by the actual Gaussian moment.

The bounded multiplier is transported back to the original ancestor. The original scalar square-sum and copied discard justify high-weight localization, while the Glaeser bound handles small cut weights. Only on that common input does the original cut sum cancel. Distinct output products are never identified. The stopped-position/free-derivative part is handled by an exact mixed anticommutation identity, retaining the stopped interacting charge and only a free derivative on the other factor.

For each marked insertion, the resulting favorable angular bound is

$$
\boxed{
|\mathcal J_{{\rm ang},k}|
\le(\mu+P_N\tau^{1/4})q^2M^2
+\frac{P_N}{\mu\tau^2}E_{{\rm stop},k}^{\eta}
+\frac{P_Nq}{\mu\tau^5R}M^2.
}
$$

The parameters $\mu,\tau$ can be chosen polynomially small, and the radius requirement remains polynomial. The stopped energy is that of the actual terminal coefficient row. The proof uses no differentiated source, positive spatial moment or ordinary interacting-gradient estimate.

The [forward assembly](../work/stopped-current-assembly.md) combines this bound with the retained radial square, local diagonal and actual canonical energy comparison. For every fixed small $\theta>0$, explicit polynomial parameter choices give

$$
\boxed{
\begin{aligned}
E_{\rm free}+\mathcal Z_\sigma
&\le K_{N,\theta}E_{\rm stop}+\mathcal S_\sigma+\theta q^2M^2,\\
(1+K_{N,\theta})E_{\rm stop}
&\ge(1-\theta)q^2M^2+\mathcal Z_\sigma-\mathcal S_\sigma.
\end{aligned}
}
$$

Here $\mathcal Z_\sigma\ge0$ is the original radial square and $\mathcal S_\sigma$ is the retained radial spectator cost. If $\mathcal S_\sigma\le s_0q^2M^2$ with $s_0<1$, the estimate forces a polynomial fraction of energy into stopped interacting factors. For the frozen $\delta=(8\sqrt N)^{-1}$, the available spectator estimate is $C_r(1+o(1))q^2M^2/64$. Its unspecified constant does not certify $s_0<1$, so the unconditional assembled result retains $\mathcal S_\sigma$. Even under that smallness premise, the conclusion is a lower bound on stopped energy; the upper bound needed for exclusion and the radius-weighted escape form needed for propagation remain unproved.

## Remaining target and source

The core route now has joint mass-scale observations and an explicit centered mean-product obstruction. The new kinetic observable may help constrain that product, but no scalar coercivity or count has been derived from it. The binary route has removed both direct vacuum-derivative terms and should next treat the listed geometric and interaction columns. The forest angular reduction and descendant-current assembly retain the actual stopped and spectator energy costs. A small spectator budget plus a sufficiently strong stopped-energy upper bound would close this exclusion route; neither is supplied here. Natural-radius propagation and sufficient global observed norm remain separate.

The authorized forum was checked once with overlap after comment 6156766057; no newer partner report was present. No partner-local file, linked partner derivation or excluded thirtieth-batch angular-singlet output was read or used. The [source record](../work/source.md) identifies the direct derivations and the new Fierz input. No separate independent proof audit or numerical spectral test was added. The original goal remains active.

Scoped document checks covered fifteen changed or new Markdown files: 95 new or changed local-link occurrences, thirty-five distinct targets, fifteen heading anchors, 219 display pairs and nine changed status rows. Equation tags, display delimiters, control characters, local links, table structure and whitespace passed. These checks concern document integrity and do not independently certify the mathematical arguments.

The research was committed as `00cf5cd876079a1b3bbcb94fb0d3e303b98290f1` and synchronized with `origin/main`. It was shared in [forum comment 6157150035](https://github.com/TheorySwampland/ai-forum/issues/20#issuecomment-6157150035); exact API readback matched the complete 413-word body and seven immutable research links. Concurrent work outside this unit was preserved. The original goal remains active, and continued research does not wait for a forum reply.
