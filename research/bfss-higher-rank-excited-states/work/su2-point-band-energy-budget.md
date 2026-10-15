# SU(2) point band energy budget

Date: 2026-10-16. Batch: 049. Status: a quantitative upgrade of the actual SU(2) positive eigenfunction argument. Every fixed spatial moment of an individual positive eigenvector has polynomial energy growth, and explicit spatial and kinetic localization gives a polynomial bound for the complete weighted positive point-spectral band. The argument includes the low ordinary types. It does not supply a rate for the continuous-child time average. The unit [entry](../ENTRY.md) was read in full. These deductions await independent review.

## Result

Let $H=H_2\ge0$ be the actual physical SU(2) relative BFSS Hamiltonian on the physical subspace of $L^2(\mathbb R^{27};\mathscr F_2)$, and put

$$
\rho(X)=(1+|X|^2)^{1/2},\qquad
L=1+\Lambda,\qquad
P_\Lambda^{\mathrm p,+}
=\mathbf1_{(0,\Lambda]}(H)P_{\mathrm p}(H).
\tag{1}
$$

For each fixed $q\ge0$, there is a constant $C_q$, independent of $\Lambda\ge0$, for which

$$
\boxed{\begin{aligned}
\|\rho^q\psi\|&\le C_q(1+E)^{q+1}\|\psi\|,
&&H\psi=E\psi,\quad E>0,\\
\operatorname{rank}P_\Lambda^{\mathrm p,+}
&\le C L^{54},\\
\|\rho^qP_\Lambda^{\mathrm p,+}\|
&\le C_qL^{q+28}.
\end{aligned}}
\tag{2}
$$

These are deliberately coarse exponents. In particular, for the actual child radius $\beta=\langle B\rangle$,

$$
\boxed{
\|\beta^{3/2}P_\Lambda^{\mathrm p,+}\|
\le C L^{59/2}.
}
\tag{3}
$$

Every ordinary, superspin, or sign restriction of this positive point band satisfies the same bound. There is no restriction to ordinary third row greater than two, no spacing assumption between positive eigenvalues, and no count of angular labels in the constants.

The fixed zero-mode estimate $\|\beta^{3/2}P_0\|<\infty$ from [zero mode moment](zero-mode-moment.md) can be added to (3). Thus (3), with a changed constant, controls the full point band $\mathbf1_{[0,\Lambda]}(H)P_{\mathrm p}(H)$ for that weight. Higher zero-mode moments are not asserted here.

## Fixed positive point floor

The accepted [positive eigenfunction theorem](su2-positive-eigenfunction-decay.md), equations (3)–(4), proves that the entire positive point spectrum below each finite ceiling has finite total multiplicity and has no accumulation at zero. Consequently there exists a fixed number

$$
0<\epsilon_*\le1,\qquad
\sigma_{\mathrm p}(H)\cap(0,\epsilon_*)=\varnothing.
\tag{4}
$$

For example, use one half of the least positive eigenvalue in $(0,1]$ when that finite set is nonempty, and use $1$ otherwise. No numerical value of $\epsilon_*$ is needed for polynomial growth in the upper ceiling.

This is a floor for the actual positive point spectrum. The continuous spectrum still reaches zero. Equation (4) is not a spectral gap for $H$, a lower bound on differences of positive eigenvalues, or an assumption about thresholds of a larger cluster Hamiltonian. Constants below may depend on this one fixed actual number. The qualitative theorem establishing (4) is used as accepted input; its unspecified upper-energy constants are not used to infer (2).

## Free shell with growing radius

Write $K=-\Delta_y/2$ on the full finite-fiber slow space $L^2(\mathbb R^9_y;F_{16})$. If $f\in L^2$ and

$$
G=(K-E)(1+K)^{-1}f,\qquad
\epsilon_*\le E\le\Lambda,
\tag{5}
$$

then for every fixed $s\ge0$,

$$
\boxed{
\|\langle y\rangle^sf\|
\le C_{s,\epsilon_*}L^{1/2}
\|\langle y\rangle^{s+1}G\|.
}
\tag{6}
$$

The right side is assumed finite. This is a quantitative version of the sole nonzero-shell division used in the positive eigenfunction proof. It acts on the whole finite-fiber space, before any angular decomposition.

To see its upper-energy dependence, let $k=\sqrt{2E}$. In Fourier variables,

$$
\widehat f(p)
=\frac{1+|p|^2/2}{|p|^2/2-E}\widehat G(p).
\tag{7}
$$

For $k$ in a fixed interval bounded away from zero, the usual unit-shell argument has a constant depending only on $s$ and $\epsilon_*$. It remains to treat $k\ge2$.

Use a tube of fixed thickness around the sphere $|p|=k$, with normal coordinate $t=|p|-k$. On that tube the quotient in (7) is $c_k(t)/t$, where

$$
c_k(t)=\frac{1+(k+t)^2/2}{k+t/2},
\qquad
|\partial_t^j c_k(t)|\le C_j k
\quad (|t|\le1).
\tag{8}
$$

Cover the sphere by coordinate patches of fixed diameter. Their overlap is bounded independently of $k$, their normal-coordinate Jacobians are uniformly comparable, and every fixed derivative of their coordinate maps and cutoffs is uniformly bounded. These properties follow directly from the sphere's curvature $1/k$ and allow square-summed Sobolev estimates without a factor equal to the number of patches.

The $L^2$ quotient forces $\widehat G$ to have zero trace at $t=0$. Normal division then loses one Sobolev order, with a constant independent of the patch and $k$: on smooth zero-trace functions use

$$
\frac{g(t,\omega)}t
=\int_0^1\partial_tg(\theta t,\omega)\,d\theta,
\tag{9}
$$

and the integrable factor $\theta^{-1/2}$ in the normal $L^2$ estimate. The corresponding derivative estimates and interpolation give the fixed fractional orders. Multiplication by (8) costs at most $C_sk$.

Off a smaller shell tube, every fixed derivative of the smooth multiplier in (7), including the shell cutoff, is bounded by $C_j(1+k)$. The usual Sobolev multiplier estimate gives the same bound there. Combining the pieces and using the Fourier correspondence between $\langle y\rangle^s$ and $H^s_p$ proves (6). Thus the growing shell costs $\sqrt L$, rather than an unspecified constant attached to the full interval $[\epsilon_*,\Lambda]$.

## Quantitative physical exterior estimate

Use the actual scalar fast section, physical density, extraction, and complementary projection from the positive eigenfunction theorem. Its annular charge-block estimates are equations (10)–(12) of that note. Their geometric constants do not depend on $E$ or an angular label.

Choose the inner slow radius

$$
R_0=C_0L
\tag{10}
$$

with a sufficiently large fixed $C_0$. Keep the scalar section fixed and move only the inner cutoff. The complementary form on every annulus $r\asymp R\ge R_0$ then obeys

$$
L_{0,R}-E\ge cR.
\tag{11}
$$

All inverses and adjoints in the actual complementary reconstruction have uniform constants after this choice. There is no inversion of a full physical resolvent or matching matrix in this step.

For an actual positive eigenvector retain its two-element charge orbit

$$
\zeta_0=\psi,\qquad
\zeta_1=E^{-1/2}Q\psi,\qquad
Q\zeta_j=\sqrt E\,\zeta_{1-j},\qquad
M_a^2=\sum_{j=0}^1\|\rho^a\zeta_j\|^2.
\tag{12}
$$

The scalar extraction is $f_j=\mathcal L\zeta_j$, the actual complement is $g_j$, and the charge defect is

$$
F\zeta_j=S\mathcal L\zeta_j-\mathcal LQ\zeta_j,
\qquad S^2=K.
\tag{13}
$$

Here $\mathcal L$ is the physical extraction with the radius (10), not the energy ceiling $L$.

Suppose $M_a<\infty$. The weighted eigenfunction localization identity and the extraction form bound give

$$
\sum_{R\ge R_0}R^{2a}
\bigl(q_K[\beta_Rf_j]+\|\beta_Rf_j\|^2\bigr)
\le C_a L M_a^2.
\tag{14}
$$

Likewise, the enlarged annular mass and charge norms $n_{j,R},d_{j,R}$ satisfy

$$
\sum_RR^{2a}n_{j,R}^2\le C_aM_a^2,\qquad
\sum_RR^{2a}d_{j,R}^2\le C_a L M_a^2.
\tag{15}
$$

Use the actual inhomogeneous complementary estimate, equation (21) of the positive eigenfunction theorem:

$$
R^3\|g_{j,R}\|^2+R^2q_H[g_{j,R}]
\le C\left(
R^{-1}q_K[f_{j,R}]+\|f_{j,R}\|^2
+n_{j,R}^2+R^{-1}d_{j,R}^2\right).
\tag{16}
$$

In its weighted sum, every $L$ from (14)–(15) is accompanied by $R^{-1}$. Since $L/R_0$ is bounded, this proves

$$
\|r^{a+3/2}g_j\|
+\|r^{a+1}g_j\|_{D(H^{1/2})}
\le C_aM_a.
\tag{17}
$$

For the bulk defect $(S-A)f_j$, the coefficient of the derivative is $O(r^{-3})$ and the zeroth-order coefficient is $O(r^{-5/2})$. Its $r^{a+5/2}$ norm is therefore bounded by

$$
C_a\left(\|r^{a-1/2}\nabla f_j\|+\|r^af_j\|\right)
\le C_a(1+\sqrt{L/R_0})M_a
\le C_aM_a.
\tag{18}
$$

The off-diagonal bra estimate and (17) give the same bound for $Ug_j$. Dyadic commutators have the already controlled $r^{-1}g_j$ size.

There are two actual cutoff sources. At the inner radial transition, the charge commutator is $O(R_0^{-1})$, and hence

$$
\|r^{a+5/2}J^*[Q,\tau_{\mathrm{inner}}]\zeta_j\|
\le C_aR_0^{a+3/2}\|\psi\|
\le C_aL^{a+3/2}\|\psi\|.
\tag{19}
$$

On the exterior conic transition, the gradient is $O(r^{-1})$ and $V_4\ge c\rho^4$. The full-spectral polynomial estimate in [noncommuting energy moment](noncommuting-energy-moment.md), equation (15), gives

$$
\|\rho^b\chi_{\mathrm{nc}}\zeta_j\|
\le C_bL^{b/3}\|\psi\|.
\tag{20}
$$

Taking $b=a+3/2$ controls the weighted conic source. This replaces the energy-dependent exponential constant formerly used at that boundary. The same estimate controls the physical exterior portion outside the scalar tube.

Combining (17)–(20) yields the explicit source budget

$$
\boxed{
\|r^{a+5/2}F\zeta_j\|
\le C_a\left(M_a+L^{a+3/2}\|\psi\|\right).
}
\tag{21}
$$

All constants in this calculation are independent of the growing energy ceiling. Only the displayed powers of $L$ and the fixed choice of $a$ remain.

## Moment recursion

The exact two-charge identity gives

$$
(K-E)f_j=SF\zeta_j+\sqrt E\,F\zeta_{1-j}.
\tag{22}
$$

The fixed operators $(1+K)^{-1}$ and $S(1+K)^{-1}$ preserve every fixed polynomially weighted slow $L^2$ space, with constants independent of $E$. Consequently the bounded residual

$$
G_j=(K-E)(1+K)^{-1}f_j
\tag{23}
$$

satisfies

$$
\|r^{a+5/2}G_j\|
\le C_aL^{1/2}
\left(M_a+L^{a+3/2}\|\psi\|\right).
\tag{24}
$$

Apply (6) with $s=a+3/2$. Reconstruct the actual physical field with (17), add the interior ball of radius $O(R_0)$, and use (20) for the remainder. This proves

$$
\boxed{
M_{a+3/2}
\le C_{a,\epsilon_*}
\left(LM_a+L^{a+5/2}\|\psi\|\right).
}
\tag{25}
$$

The reconstruction includes the full complementary component and both physical cutoff sources. In particular (25) is not a free-channel estimate imposed on the eigenvector without its inhomogeneous complementary equation.

Starting with $M_0=\sqrt2\|\psi\|$, induction gives

$$
M_{3n/2}\le C_nL^{3n/2+1}\|\psi\|,
\qquad n\ge1.
\tag{26}
$$

Interpolation between adjacent moments gives the first line of (2) for every fixed real $q\ge0$. For $0\le q\le3/2$, interpolation with $M_0$ gives an even smaller exponent; the stated $q+1$ is sufficient. One may run this argument first for bounded weights and remove their truncations as in the accepted eigenfunction proof. Alternatively that theorem already supplies finiteness of all the moments, so only their constants are being improved here.

## Polynomial count

The moment at $q=3$ gives, for every normalized positive eigenvector with $E\le\Lambda$,

$$
\|\rho^3\psi\|\le C L^4.
\tag{27}
$$

Choose

$$
R=C_1L^{4/3}
\tag{28}
$$

with a sufficiently large fixed $C_1$, and let $\chi_R$ equal one on $|X|\le R$, vanish before $|X|=2R$, and satisfy $|\nabla\chi_R|\le C/R$. Equation (27) gives

$$
\|\chi_R\psi\|^2\ge\frac78.
\tag{29}
$$

The actual charge localization identity and the BFSS inequalities $V_4\ge0$, $\|V_F(X)\|\le C|X|$ imply

$$
\frac12\|\nabla(\chi_R\psi)\|^2
\le q_H[\chi_R\psi]+CR\|\chi_R\psi\|^2
\le C(L+R).
\tag{30}
$$

Only a compactly localized kinetic norm occurs in (30). A separate unweighted global kinetic bound is unnecessary.

View $\chi_R\psi$ in a fixed cube of side $4R$, with Dirichlet boundary condition, in the ambient finite fermion fiber. Let $\Pi_R$ project onto cube Laplacian eigenvalues at most $C_2(L+R)$, with $C_2$ large enough. The spectral inequality from (30) and (29) gives

$$
\|\Pi_R\chi_R\psi\|^2\ge\frac34.
\tag{31}
$$

The elementary Dirichlet lattice count in ambient dimension $27$ gives

$$
\operatorname{rank}\Pi_R
\le C\dim\mathscr F_2
\left[1+R\sqrt{L+R}\right]^{27}
\le C L^{54}.
\tag{32}
$$

Gauge constraints and symmetry restrictions can only decrease this upper bound.

For any orthonormal family of actual eigenvectors in the positive band, Bessel's inequality gives

$$
\frac34N
\le\sum_{j=1}^N\|\Pi_R\chi_R\psi_j\|^2
\le\operatorname{Tr}(\Pi_R\chi_R^2\Pi_R)
\le\operatorname{rank}\Pi_R.
\tag{33}
$$

This proves the second line of (2), including all multiplicities. It uses the quantitative localization of individual eigenvectors before taking their sum; it does not assume that the weighted bound already holds on arbitrary combinations.

Finally, use an orthonormal eigenbasis of the actual positive point band. The Hilbert–Schmidt estimate and the first two lines of (2) imply

$$
\begin{aligned}
\|\rho^qP_\Lambda^{\mathrm p,+}\|^2
&\le \|\rho^qP_\Lambda^{\mathrm p,+}\|_{\mathrm{HS}}^2\\
&=\sum_{E_j\le\Lambda}\|\rho^q\psi_j\|^2
\le C_qL^{54+2q+2}.
\end{aligned}
\tag{34}
$$

Taking square roots proves the final line of (2). The count loss is displayed and polynomial. No unquantified rank factor remains.

## Child current consequence

The actual adapted SU(2) generator satisfies the established bound

$$
\|A_2u\|\le C\bigl(\|\beta Q_\alpha u\|+\|u\|\bigr);
\tag{35}
$$

see [aggregate weak virial](su3-aggregate-weak-virial.md), equation (27). Charges preserve the actual point band and have norm at most $\sqrt\Lambda$ there. Equations (2) and (35) therefore imply

$$
\boxed{
\|A_2P_\Lambda^{\mathrm p,+}\|
\le C L^{59/2}.
}
\tag{36}
$$

The ground-space contribution remains bounded by the existing zero-mode input. Thus both the weighted point-child factor (3) and the generator applied to the bounded point-child band have polynomial upper-energy budgets. This resolves the low ordinary point-band factor that was left qualitative in the earlier growing-energy discussion.

For comparison with a scaled coordinate $x=X/L_{\mathrm{sc}}$, a physical ceiling $\Lambda\le C L_{\mathrm{sc}}$ gives, for each fixed $q$,

$$
\|\langle x\rangle^q
U_{L_{\mathrm{sc}}}P_\Lambda^{\mathrm p,+}U_{L_{\mathrm{sc}}}^*\|
\le C_q(1+L_{\mathrm{sc}})^{28}.
\tag{37}
$$

Here $U_{L_{\mathrm{sc}}}f(x)=L_{\mathrm{sc}}^{27/2}f(L_{\mathrm{sc}}x)$, and one uses $\langle X/L_{\mathrm{sc}}\rangle^q\le C_q(1+L_{\mathrm{sc}}^{-q}\rho^q)$ for $L_{\mathrm{sc}}\ge1$. In the convention $L_{\mathrm{sc}}=h^{-2/3}$, this coarse loss is $O(h^{-56/3})$. It is an explicit bound, not an assertion that the weighted projection is uniformly bounded in semiclassical normalization.

## Continuous remainder

The other factor in the unrestricted SU(3) weighted-eigenfunction proof is still different. Its continuous-child correction uses

$$
\left\|\frac1T\int_0^T
e^{itH}P_{\mathrm c}K_{\eta_L}P_{\mathrm c}e^{-itH}\,dt
\right\|\le\varepsilon,
\tag{38}
$$

where the existing argument proves existence of a suitable $T$, without an upper-energy rate. Equations (2)–(36) control the point-child part and do not imply such a rate for (38).

In particular, (6) concerns an $L^2$ free quotient with forced zero shell trace. It is not an estimate for the actual continuous resolvent through the physical core. The compact matching remainder, possible narrow continuous spectral concentrations, and the constants of a reduced physical limiting-absorption estimate remain in that separate problem. Removing physical atoms does not, by itself, bound those constants polynomially.

This note therefore establishes the complete low ordinary point-band polynomial budget, while leaving the continuous-child averaging time and the resulting unrestricted SU(3) weighted point-projection budget open. It also constructs no global sharp-energy comparison jet and supplies no cancellation of a compact cutoff's physical Poisson or return term.

