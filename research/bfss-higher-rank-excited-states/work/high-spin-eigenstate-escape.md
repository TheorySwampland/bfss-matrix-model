# High-spin eigenstate escape

Date: 2026-10-12. Status: a new analytic consequence for the actual quantum operator, pending independent review. The unit [ENTRY.md](../ENTRY.md) and [STATUS.md](../STATUS.md) were read in full. This note uses the strict finite-configuration inequality in [full-classical-obstruction.md](full-classical-obstruction.md); it does not repeat the classical minimization or assume a global quantum quantization of that inequality.

Batch-008 update: for the four-row rectangular superspin family and either conjugation sign, [growing-radius-eigenstate-escape.md](growing-radius-eigenstate-escape.md) strengthens the subthreshold conclusion to $O(k^{-\infty})$ norm in one ball $|X|\le c_*k^{8/15}$. It uses the new quantitative classical/quantum radius gap and an explicit threshold upper remainder. The general fixed-scaled-radius result below retains its broader angular scope.

## Result

Let $H=h_3$ be the specified physical SU(3) BFSS Hamiltonian. Suppose $k\to\infty$, $\Psi_k$ are normalized eigenvectors in ordinary Spin(9) isotypic subspaces with highest weights $\lambda^{(k)}$, and

$$
H\Psi_k=E_k\Psi_k,
\qquad
\frac{\lambda^{(k)}}k\longrightarrow\Lambda,
\qquad \Lambda_3>0.
$$

Put $F_\Lambda=F(\Lambda_2,\Lambda_3,\Lambda_4)$, with $F$ the exact classical SU(2) minimum. If

$$
\limsup_{k\to\infty}\frac{E_k}{k^{4/3}}\le F_\Lambda,
\tag{1}
$$

then for every fixed $R<\infty$ and every $M<\infty$,

$$
\boxed{
\left\|\mathbf1_{\{|X|\le Rk^{1/3}\}}\Psi_k\right\|
\le C_{R,M}k^{-M}
\quad\text{for all sufficiently large }k.
}
\tag{2}
$$

The constants and starting index may depend on $R,M$ and the limiting angular data. No bound uniform in a growing $R$ is asserted.

The [sharp ordinary exterior asymptotic](su2-semiclassical-trial.md) gives $k^{-4/3}\inf\sigma_{\mathrm{ess}}(H_{\lambda^{(k)}})\to F_\Lambda$. Consequently (2) applies to every sequence of ordinary-sector eigenstates below its sector's essential threshold, and also to eigenstates whose excess above that threshold is $o(k^{4/3})$. Thus a possible high-spin bound-state family cannot remain at the usual coordinate scale $k^{1/3}$: its entire probability leaves every fixed multiple of that scale, faster than any fixed inverse power of $k$.

The [sharp exact superspin threshold asymptotic](superspin-threshold-asymptotic.md) now gives the same conclusion for every positive-superspin subthreshold sequence with $\kappa^{(k)}/k\to\Lambda$, $\Lambda_3>0$, in either prescribed canonical color-conjugation sign, including a sign varying with $k$. Its energy satisfies (1) automatically. The representation transfer is detailed below.

The result is conditional on the existence of those eigenvectors. It establishes neither their existence nor their absence, and it does not describe their radial decay at infinity. The separate [global spectral-bottom theorem](global-high-spin-bottom.md) now shows that their leading energy coefficient equals $F_\Lambda$ and that any subthreshold binding gap is $o(k^{4/3})$. The present argument gives the additional necessary spatial regime.

## Exact scaling

The coordinate space has real dimension $9\dim\mathfrak{su}(3)=72$. With

$$
X=k^{1/3}Y,
\qquad h=k^{-1},
\qquad u_k(Y)=k^{12}\Psi_k(k^{1/3}Y),
$$

the dilation is unitary. The eigenvalue equation becomes

$$
H_hu_k=e_ku_k,
\qquad
H_h=-\frac{h^2}{2}\Delta_Y+V_4(Y)+hV_F(Y),
\qquad e_k=\frac{E_k}{k^{4/3}}.
\tag{3}
$$

Here $V_F$ is the fixed finite Clifford matrix, linear in $Y$. On every fixed coordinate ball, its matrix norm and all coefficient derivatives are uniformly bounded, so $hV_F$ is a lower-order term there. This local statement does not replace $V_F$ by a global bound $-C|Y|$, and does not discard its cancellation with fast bosonic zero-point energy in the separating region.

No separate global expectation of kinetic, quartic, or absolute Yukawa energy is assumed. An eigenvector belongs to $D(H)$; its differential equation holds distributionally in the unreduced coordinate representation. The gauge-invariant distributional equation follows from the physical operator equation by averaging arbitrary test functions over the compact gauge group. Local ellipticity gives the usual local regularity. All operator products below may instead be read distributionally, so they require no additional global moment hypothesis.

## Highest-weight equation

First take $u_k$ in a highest-weight line of an ordinary Spin(9) copy. Write the infinitesimal generators as

$$
J_A=L_A^{\mathrm{orb}}+S_A,
$$

where $S_A$ are fixed finite Clifford matrices. Choose a Cartan basis $H_1,\ldots,H_4$ and positive-root vectors $E_\alpha$ in $\mathfrak{so}(9)_\mathbb C$. With $\nu_k=h\lambda^{(k)}$, the exact equations are

$$
(hJ_{H_j}-\nu_{k,j})u_k=0,
\qquad hJ_{E_\alpha}u_k=0.
\tag{4}
$$

These are exact representation equations, not conditions only on angular expectation values. A vector in an ordinary isotypic subspace is in the domains of the rotation generators, since they act on its finite-dimensional representation factor. The equations retain both orbital and fermionic spin.

The principal symbol of $hL_A^{\mathrm{orb}}$ is the corresponding component of

$$
\mathcal L(Y,\Pi)=Y\Pi^T-\Pi Y^T\in\mathfrak{so}(9)^*.
$$

The Clifford term in $hJ_A$ is $O(h)$ on the whole Hilbert space. At the classical-symbol level, (4) prescribes $\mathcal L_{H_j}=\nu_j$ and $\mathcal L_{E_\alpha}=0$. Each root component is a complex combination of two real moment coordinates, so vanishing of the positive-root components makes both of those real coordinates vanish. Thus all non-Cartan components vanish and the complete moment matrix is the canonical Cartan two-form with skew singular values $\nu_1,\ldots,\nu_4$. This uses the full highest-weight system, not just a quadratic Casimir.

## Uniform compact gap

Fix a coordinate ball $|Y|\le R_1$. Define

$$
\mathcal H(Y,\Pi)=\frac12|\Pi|^2+V_4(Y).
$$

The strict classical theorem says

$$
\mathcal L(Y,\Pi)=\mathcal L_\Lambda
\quad\Longrightarrow\quad
\mathcal H(Y,\Pi)>F_\Lambda
\tag{5}
$$

at every finite phase-space point. This implies a positive gap on the specified coordinate ball at bounded energy. Indeed, $\mathcal H\le F_\Lambda+1$ forces $|\Pi|\le\sqrt{2(F_\Lambda+1)}$. The constrained set is then compact. If its minimum could equal $F_\Lambda$, a minimizing sequence would converge to a finite point contradicting (5).

Consequently there is an $\eta_{R_1}>0$ such that no point with $|Y|\le R_1$ obeys simultaneously

$$
\mathcal H(Y,\Pi)=e,
\quad
\mathcal L_{H_j}(Y,\Pi)=\nu_j,
\quad
\mathcal L_{E_\alpha}(Y,\Pi)=0,
\tag{6}
$$

whenever $0\le e\le F_\Lambda+\eta_{R_1}$ and $\nu$ lies in a sufficiently small fixed neighborhood of $\Lambda$. The same compactness argument proves this uniform neighborhood statement. It also covers the case where the exact constrained set in the ball is empty.

Assumption (1) and $\nu_k\to\Lambda$ place the parameters $(e_k,\nu_k)$ in that region for all sufficiently large $k$. No convergence rate for either parameter is required at a fixed $R_1$.

## Joint ellipticity

Let

$$
A_h=H_h-e_k,
\qquad B_{j,h}=hJ_{H_j}-\nu_{k,j},
\qquad C_{\alpha,h}=hJ_{E_\alpha}.
$$

Consider the fourth-order differential expression

$$
\mathcal P_h=A_h^*A_h
 +\sum_{j=1}^4B_{j,h}^*B_{j,h}
 +\sum_{\alpha>0}C_{\alpha,h}^*C_{\alpha,h}.
\tag{7}
$$

All terms annihilate $u_k$ distributionally by (3)–(4). Its scalar leading semiclassical symbol is

$$
p_{e,\nu}(Y,\Pi)
=(\mathcal H(Y,\Pi)-e)^2
 +\sum_j|\mathcal L_{H_j}(Y,\Pi)-\nu_j|^2
 +\sum_{\alpha>0}|\mathcal L_{E_\alpha}(Y,\Pi)|^2.
\tag{8}
$$

Different root normalizations multiply individual positive summands by fixed constants and make no difference to the argument. Equation (6) makes (8) strictly positive on $|Y|\le R_1$. For large momentum its first term grows like $|\Pi|^4/4$. Compactness at bounded momentum therefore yields a uniform estimate

$$
p_{e_k,\nu_k}(Y,\Pi)\ge c_{R_1}\langle\Pi\rangle^4
\qquad(|Y|\le R_1)
\tag{9}
$$

for all sufficiently large $k$. All lower-order symbol coefficients, including the finite matrix spin and Yukawa terms, have uniformly bounded symbol seminorms on this fixed coordinate region. In particular, they enter with at least one power of $h$ relative to the displayed scalar symbol. The parameter sequences need not have expansions in powers of $h$: bounded parameter dependence and the uniform gap suffice.

Here is the local parametrix step with the localization boundary specified. Choose $\chi,\zeta\in C_c^\infty$ such that $\chi=1$ on $|Y|\le R$, $\zeta=1$ near $\operatorname{supp}\chi$, and $\operatorname{supp}\zeta\subset\{|Y|<R_1\}$. Extend $\mathcal P_h$ outside this latter compact region to a globally elliptic matrix differential operator with principal symbol comparable to $\langle\Pi\rangle^4$, using the identity matrix times $(1-h^2\Delta)^2$ away from the region. The extension agrees with $\mathcal P_h$ near $\operatorname{supp}\zeta$.

The elliptic symbolic inverse gives a parametrix $Q_h$ of order $-4$, with errors $O(h^\infty)$ on $L^2$. Its coefficients and remainder estimates are uniform because of (9). Applied to $\zeta u_k$, the extended equation reads

$$
\widetilde{\mathcal P}_h(\zeta u_k)
 =[\mathcal P_h,\zeta]u_k.
$$

Hence

$$
\chi u_k
=\chi Q_h[\mathcal P_h,\zeta]u_k+O_{L^2}(h^\infty).
\tag{10}
$$

The commutator is supported where $\nabla\zeta$ or its higher derivatives are nonzero, a positive distance from $\operatorname{supp}\chi$. The off-diagonal parametrix kernel is $O(h^\infty)$ with all derivatives there. Move the finitely many commutator derivatives onto that kernel. The resulting operator is $O(h^\infty):L^2\to L^2$, so the global normalization $\|u_k\|=1$ proves

$$
\|\chi u_k\|=O(h^\infty).
\tag{11}
$$

This also treats arbitrarily large momentum over the compact coordinate ball, since the ellipticity in (9) is of order four at momentum infinity. There is no unproved assumption of local or global momentum tightness in (11). The standard symbolic inverse and pseudolocality used here are developed in [Zworski, *Semiclassical Analysis*, §4.7, Theorem 4.29, and §8.4](https://math.jhu.edu/~lindblad/633/Zworski_final.pdf). The compact gap and the particular joint operator (7) are the present application.

## Whole isotypic subspace

Selecting a highest-weight vector does not restrict the final claim to a preferred magnetic component. On the energy-$E_k$ subspace of the ordinary type $\lambda^{(k)}$, write the representation as

$$
V_{\lambda^{(k)}}\otimes\mathcal M_k.
$$

A radial multiplication operator $\chi(|Y|)$ commutes with the physical Spin(9) action. Its positive squared localization form consequently has the form $1\otimes T_k$ on this subspace. The estimate (11) is uniform for every normalized vector in the highest-weight line tensored with an arbitrary vector of $\mathcal M_k$: the proof uses only its norm and the fixed parameters $(e_k,\nu_k)$. It therefore bounds $\|T_k\|$ by every power of $h$, and gives the same localization estimate on the entire isotypic eigenspace, including arbitrary linear combinations of its magnetic components and multiplicity copies.

Taking $\chi=1$ on the requested ball and returning through the unitary dilation proves (2).

## Superspin and conjugation

The same conclusion holds for a normalized eigenvector of positive energy in an exact superspin sector $\kappa^{(k)}$, provided $\kappa^{(k)}/k\to\Lambda$ with $\Lambda_3>0$ and the energy assumption (1) is imposed. On positive spectral support the [exact normalized-charge factorization](superspin-route.md) gives

$$
U_{\mathrm{ordinary}}=V_{256}\otimes W_{\mathrm{superspin}},
\qquad V_{256}=44\oplus84\oplus128.
$$

Every ordinary type occurring in $V_{256}\otimes V_{\kappa^{(k)}}$ differs from $\kappa^{(k)}$ by a bounded amount in highest-weight coordinates, independent of $k$. Thus all its scaled ordinary highest weights lie in the same fixed neighborhood of $\Lambda$ used above. Their projections commute with $H$. Radial localization also commutes with those ordinary projections, so the uniform ordinary estimate sums orthogonally to give (2) for the superspin vector.

This argument does not require radial localization to commute with the nonlocal normalized charges or with superspin itself. It uses the exact representation decomposition on the positive-energy eigenspace. A prescribed color-conjugation sign can be retained throughout, since it changes none of the equations or estimates.

The [exact superspin threshold theorem](superspin-threshold-asymptotic.md) proves

$$
k^{-4/3}\tau^W_{\kappa^{(k)},\chi_k}\longrightarrow F_\Lambda
\qquad(\chi_k\in\{\pm1\})
$$

for arbitrary integral or half-integral weight sequences with the stated limit. Hence (1) is automatic for every exact superspin/conjugation subthreshold eigenvector sequence. It is also automatic when its excess above the exact threshold is $o(k^{4/3})$. No independent energy assumption is needed in either of those cases.

## Consequence and limit

For every such ordinary or exact superspin/conjugation subthreshold eigenstate sequence, the random variables $|X|/k^{1/3}$ tend to infinity in probability. If any positive radial moment happens to be finite, the same conclusion forces

$$
k^{-s/3}\langle|X|^s\rangle_{\Psi_k}\longrightarrow\infty
\qquad(s>0),
$$

with $+\infty$ permitted; no finite-moment assumption was used to establish the escape itself.

The result identifies the necessary regime for further binding work: separation grows relative to the internal high-spin scale. It does not show that probability lies in a particular $2+1$ tube at a quantitative growing radius, determine the first adiabatic correction, or control the sign of a possible small threshold gap. Neither classical strictness nor the compact elliptic estimate alone controls the escaping region.

The companion [coherent-state bound](localized-coherent-bound.md) gives an explicit form remainder on growing coordinate cores. The new [global lower comparison](global-high-spin-bottom.md) combines that core estimate with an occupation-uniform treatment of the actual exterior form and proves the sharp spectral-bottom asymptotic. It resolves the earlier exterior gap recorded in [semiclassical-channel-gap.md](semiclassical-channel-gap.md), while leaving the existence and sign of a subleading binding correction open.
