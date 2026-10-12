# Projected block equation

## Result

The first-root projection of an actual positive-energy eigenstate satisfies a coupled first-order equation with explicit sources. The equation retains the exact compressed diagonal, controls the sum over a chart-dependent choice of charge, and gives a residual in the dual of the canonical slow form domain. Its coefficients are physical block states. They are not thereby internal eigenvectors or point-spectrum atoms.

Let $h_N\Psi=\varepsilon\Psi$, $\|\Psi\|=1$, and $\varepsilon>0$. Use the binary [ordered root partition](root-partition.md), its measured $t\le2$ cutoff, and the exact slice and fast line from [First block line projection](block-line-projection.md). On each discrete branch $\alpha$, fix the selected unit spinor $v_\alpha$ once and for all. Define the exact physical charge pair

$$
\Psi_{\alpha0}=\Psi,
\qquad
\Psi_{\alpha1}=\varepsilon^{-1/2}Q_{v_\alpha}\Psi.
\tag{1}
$$

Both vectors are normalized physical $\varepsilon$-eigenvectors, and $Q_{v_\alpha}\Psi_{\alpha j}=\sqrt\varepsilon\,\Psi_{\alpha,1-j}$. The cutoff is $f_\alpha=\zeta(t_\alpha)g_\alpha$, where $g_\alpha$ contains the radial exterior cutoff and the root partition. Put

$$
\begin{aligned}
u_{\alpha j}&=U_\alpha f_\alpha\Psi_{\alpha j},
&\widetilde u_{\alpha j}&=U_\alpha g_\alpha\Psi_{\alpha j},\\
\eta_{\alpha j}&=J_\alpha^*u_{\alpha j},
&w_{\alpha j}&=(1-P_\alpha)u_{\alpha j},\\
J_\alpha\eta&=\chi_\alpha\eta,
&P_\alpha&=J_\alpha J_\alpha^*.
\end{aligned}
\tag{2}
$$

Here $U_\alpha$ is the exact slice-density unitary. The phase of the even, gauge-equivariant normalized section $\chi_\alpha$ is that of [Ordered line connection](block-line-connection.md). Write $B=\|b\|$ for the full slow radius and $D_\alpha=D^s_{v_\alpha}$ for the canonical selected slow charge. All coefficient norms below are summed in the Hilbert direct sum over branches.

The actual projected equation is

$$
\boxed{
(D_\alpha+W_\alpha)\eta_{\alpha j}
=\sqrt\varepsilon\,\eta_{\alpha,1-j}
+\kappa^{\rm geom}_{\alpha j}
+\kappa^t_{\alpha j}+e_{\alpha j},
\qquad
W_\alpha=c_{v_\alpha}(A_\alpha)
+J_\alpha^*\mathcal R_{v_\alpha}J_\alpha.
}
\tag{3}
$$

The three sources are defined exactly in (15)--(16). The sign of the Berry term in $W$ is positive for $A=-i\langle\chi,d\chi\rangle_f$. The compressed remainder is a multiplication operator; no derivative of the slow coefficient is hidden in $W$.

To state uniform bounds without counting charts, choose an orthonormal real spinor basis $(e_\beta)_{\beta=1}^{16}$, set $\Psi_\beta=Q_{e_\beta}\Psi/\sqrt\varepsilon$, and define the actual exterior tail budgets

$$
\nu_0(R)=\int_{r\ge R}|\Psi|^2,
\qquad
\nu_1(R)=\sum_{\beta=1}^{16}\int_{r\ge R}|\Psi_\beta|^2.
\tag{4}
$$

Thus $\nu_0\le1$ and $\nu_1\le16$. For $0<\varepsilon\le b_*/(2N)$ and $R\gg N^{23/2}$, the sources satisfy

$$
\boxed{
\begin{aligned}
\|B\kappa^{\rm geom}_j\|&\le CN^2\sqrt{\nu_j(R)},\\
\|B^{3/2}\kappa^t_j\|&\le CN^{45/4}\sqrt{\nu_j(R)},\\
\|B^{3/2}e_j\|&\le CN^{39/4}\sqrt{\nu_j(R)},\\
\|BW\eta_j\|&\le CN^{14}\sqrt{\nu_j(R)}.
\end{aligned}
}
\tag{5}
$$

Constants may depend on $b_*$, but not on rank, the number of branches, or the original eigenstate. These are additive estimates for the actual state. No moment of the retained coefficient is assumed.

For the ordinary canonical equation, define

$$
s_j=\kappa^{\rm geom}_j+\kappa^t_j+e_j-W\eta_j.
$$

Then

$$
\boxed{
D\eta_0=\sqrt\varepsilon\,\eta_1+s_0,
\qquad D\eta_1=\sqrt\varepsilon\,\eta_0+s_1,
\qquad
\|Bs_j\|\le CN^{14}\sqrt{\nu_j(R)},
\qquad
\|s_j\|\le\frac{CN^{14}}R\sqrt{\nu_j(R)}.
}
\tag{6}
$$

Here $D=\bigoplus_\alpha D_\alpha$ on the direct sum of physical slow spaces. In particular, $D^2=H_s$, the direct sum of the two physical internal Hamiltonians and free relative-center Hamiltonian in each branch.

In the dual of the energy-scaled form domain, (6) gives

$$
\boxed{
\left\|(H_s+\varepsilon)^{-1/2}(H_s-\varepsilon)\eta_0\right\|
\le\sqrt{\|s_0\|^2+\|s_1\|^2}
\le\frac{CN^{14}}R\sqrt{\nu_0(R)+\nu_1(R)}.
}
\tag{7}
$$

The left side is understood as a form-dual expression, not a claim that $\eta_0\in D(H_s)$. At $\varepsilon\asymp N^{-1}$ and $R\gg N^{29/2}$, it is $o(\sqrt\varepsilon)$ times the displayed tail budget. A positive retained norm, a nonzero compact limit, or an internal spectral atom does not follow from this residual estimate.

The stronger weight $B^{3/2}$ in (5) applies to the off-block cutoff and intrinsic off-diagonal feedback. The geometric source is kept separately. A $B^{3/2}$ estimate for the complete geometric localization source would require additional moment information or a cancellation between chart representations; neither is used here.

## Chart-dependent charge

The full physical charge algebra gives $Q_v^2=h_N$ for every real unit $v$, and charges preserve the energy eigenspace. Hence all the partners in (1) and (4) are well defined without a loss proportional to $\varepsilon^{-1/2}$ in their norms.

For any nonnegative weights $a_\alpha(X)$ with $\sum_\alpha a_\alpha\le1$, the positive real spinor matrix obeys

$$
\sum_\alpha a_\alpha v_\alpha v_\alpha^t\le I_{16}.
$$

Therefore, pointwise,

$$
\boxed{
\sum_\alpha a_\alpha|\Psi_{\alpha1}|^2
\le\sum_{\beta=1}^{16}|\Psi_\beta|^2.
}
\tag{8}
$$

This controls all scalar localization budgets and weighted moments for the partner family by sixteen fixed eigenvectors. In particular its total localized norm is at most sixteen, rather than the number of branches. The same argument with $a_\alpha$ proportional to a nonnegative derivative density controls first-order cutoff sources.

For a real scalar multiplier $f$ and a unit spinor $v$, the exact symbol identity is

$$
\|[Q_v,f]\Phi\|^2
=\frac12\int|\nabla f|^2|\Phi|^2.
\tag{9}
$$

This formula is independent of $v$. Consequently (8) controls the summed cutoff defect even when the charge varies with the discrete chart label. The spinor is constant within a chart; a background-dependent spinor would introduce additional derivative terms and is not used.

There is also an exact matrix formulation. The cyclic Clifford module generated by $\Psi$ has finite dimension $d\le2^{16}$. Choose an orthonormal basis whose first vector is $\Psi$ and place its vectors in the columns of $\boldsymbol\Psi$. Then

$$
Q_v\boldsymbol\Psi=\sqrt\varepsilon\,\boldsymbol\Psi\gamma(v),
\qquad \gamma(v)^*=\gamma(v),\qquad \gamma(v)^2=I.
\tag{10}
$$

Right multiplication by $\gamma(v_\alpha)$ preserves the pointwise Hilbert--Schmidt density on every chart. All left-acting slice, projection, and source operators commute with this constant right action. Thus (3) can equivalently be written as one matrix equation with right factor $\gamma(v_\alpha)$; its partner source has exactly the same Hilbert--Schmidt norm. Keeping the matrix unnormalized preserves $\Psi$ as an actual column and costs only the rank-independent bound $d\le2^{16}$. An arbitrary eigenvector need not lie in one irreducible 256-dimensional multiplet. The scalar-pair formulation (8) uses the smaller factor sixteen.

## Exact projection

On one binary branch the full physical charge is

$$
UQ_vU^{-1}=E_v+D_v^s+\mathcal R_v.
\tag{11}
$$

The exact remainder includes the missing-momentum slow derivative, the quadratic fast curvature, and the combined density and cubic Clifford term, as proved in [First block line projection](block-line-projection.md#charge-remainder). The selected fast charge is self-adjoint on its complete fiber, $E_v\chi=0$, and hence $J^*E_v=0$ on its domain.

Put $\xi_\mu=(1-P)\partial_\mu\chi$ and $A_\mu=-i\langle\chi,\partial_\mu\chi\rangle_f$. The exact contraction identity is

$$
D_v^s(J^*u)
=J^*D_v^su-c_v(A)J^*u
-i\sum_\mu c_{v\mu}\langle\xi_\mu,(1-P)u\rangle_f.
\tag{12}
$$

Equivalently $J^*D_v^sJ=D_v^s+c_v(A)$. In the binary remainder, the coefficient of each slow derivative is odd in fast fermions, whereas $\chi$ and its parameter derivatives are even. Thus

$$
J^*C_\mu(t)J=0,
\qquad J^*C_\mu(t)\partial_\mu\chi=0.
\tag{13}
$$

Consequently $J^*\mathcal R_vJ$ is the Hermitian multiplication operator obtained by compressing its quadratic-curvature and cubic-Clifford terms. No slow derivative survives this diagonal compression.

Before projection, the actual cutoff equation is

$$
(E_v+D_v^s+\mathcal R_v)u_{\alpha j}
=\sqrt\varepsilon\,u_{\alpha,1-j}
+U_\alpha[Q_{v_\alpha},f_\alpha]\Psi_{\alpha j}.
\tag{14}
$$

Separate its cutoff source using $f_\alpha=\zeta(t_\alpha)g_\alpha$:

$$
\begin{aligned}
\kappa^{\rm geom}_{\alpha j}
&=J_\alpha^*U_\alpha\zeta(t_\alpha)
[Q_{v_\alpha},g_\alpha]\Psi_{\alpha j},\\
\kappa^t_{\alpha j}
&=J_\alpha^*U_\alpha[Q_{v_\alpha},\zeta(t_\alpha)]
g_\alpha\Psi_{\alpha j}.
\end{aligned}
\tag{15}
$$

Writing $u=J\eta+w$, define the intrinsic feedback exactly by

$$
e_{\alpha j}
=-J_\alpha^*\mathcal R_{v_\alpha}w_{\alpha j}
-i\sum_\mu c_{v_\alpha\mu}
\langle\xi_{\alpha\mu},w_{\alpha j}\rangle_f.
\tag{16}
$$

Apply $J^*$ to (14), use (12)--(13), and move the diagonal terms to the left. This proves (3), including all signs and all source terms.

Gauge equivariance of $u$ and the even neutral section makes each $\eta_{\alpha j}$ an ordinary physical slow coefficient, as in [Physical block transfer](physical-block-transfer.md). The canonical selected slow charge therefore squares to the physical slow Hamiltonian. A common fast line for all sixteen spinors is unnecessary.

## Tail budget

Write $M_{0j},Q_{0j}$ for the total norm and full physical form of the pre-$t$-cutoff family $g_\alpha\Psi_{\alpha j}$. The root partition gives the pointwise estimate

$$
\sum_\alpha r^2|\nabla g_\alpha|^2
\le CN^4\mathbf1_{\{r\ge R\}}.
\tag{17}
$$

The radial transition is supported in $R\le r\le2R$, which accounts for its contribution to this bound. Equations (8)--(9) and the exact eigenstate localization identity imply

$$
M_{0j}\le\nu_j(R),
\qquad
Q_{0j}\le\varepsilon M_{0j}
+\frac{CN^4}{R^2}\nu_j(R).
\tag{18}
$$

Define $\mathcal T_{2j}$ by the measured second-moment formula of the root partition, using $M_{0j},Q_{0j}$. Applying the same proof to each partner family gives

$$
\begin{aligned}
\mathcal T_{2j}
&=CN^3\left\{\frac{Q_{0j}}{R^2}
+\left(\frac{C_N}{R}+\frac1{R^4}\right)M_{0j}\right\},\\
Q_j&\le\varepsilon M_j
+\frac{CN^4}{R^2}\nu_j(R)+CN^3\mathcal T_{2j},
\qquad M_j\le M_{0j}.
\end{aligned}
\tag{19}
$$

All the moving-block, capture, and complement estimates are homogeneous quadratic estimates in these actual vectors. Thus, at the stated exterior scale,

$$
\begin{aligned}
Q_j+\mathcal S_j&\le CN^{-1}\nu_j(R),\\
\mathcal L_j&\le CN^{7/2}R^{-1}\nu_j(R),\\
\mathcal W_{1j}:=\sum_\alpha\int B\|w_{\alpha j}(b)\|_f^2\,db
&\le CN^{7/2}\nu_j(R),\\
\mathcal K_{wj}:=\sum_\alpha\|\nabla_bw_{\alpha j}\|^2
&\le CN^5\nu_j(R).
\end{aligned}
\tag{20}
$$

The last two estimates use [Block complement moment](block-complement-moment.md): retain the factor $B$ in the frozen gap, then bound the slow kinetic energy of the complement using its slow charge form and the integrable lower bound $F_s\ge-C_NB$. They assert a first moment and an unweighted slow gradient for $w$, not for the retained coefficient $\eta$.

For fixed $N$, both $\nu_j(R)$ tend to zero as $R\to\infty$. This follows from the sixteen fixed $L^2$ partners and does not assume a radius moment. No uniform rate for these tails, or comparison of $\nu_j(R)$ with the retained norm beyond $2R$, is asserted.

## Projected remainder row

The Gaussian row estimate can be seen directly from the exact binary remainder. For a background with gap $g$, set $n_f=8\dim\mathfrak n$ and $\rho=1+B/g$. The fast moments give

$$
\||t|^2\chi\|\le Cn_f\rho^2/g,
\qquad
\||t|\chi\|\le C\sqrt{n_f}\rho/\sqrt g.
\tag{21}
$$

The quadratic curvature row is bounded by the first expression. The cubic Clifford multiplier has operator norm at most $CN^{5/2}/g$. The derivative coefficients satisfy the same adjoint-Casimir row bound as in the actual capture proof; after contraction with the Gaussian their norm is at most $C\sqrt{Nn_f}\rho/g^{3/2}$. Therefore, for an arbitrary fast vector $z(b)$ with the indicated slow derivatives,

$$
\begin{aligned}
\|J^*\mathcal R_vz\|_s
&\le a_0(b)\|z\|_f+a_1(b)\|\nabla_{b_\perp}z\|_f,\\
a_0&=C(n_f\rho^2+N^{5/2})/g,
\qquad a_1=C\sqrt{Nn_f}\rho/g^{3/2}.
\end{aligned}
\tag{22}
$$

Here only the eight slow spatial components perpendicular to the slicing axis occur in $b_\perp$. This estimate uses a Gaussian bra against an arbitrary input; it is not a restriction of the input to finitely many oscillator levels. The complete row calculation is recorded in [Projected line row](block-line-row.md).

On every relevant root background $B\ge R/2$, $g\ge B/(16N^{3/2})$, and $\rho\le CN^{3/2}$. Hence

$$
a_0\le CN^{13/2}/B,
\qquad a_1\le CN^{21/4}/B^{3/2}.
\tag{23}
$$

The normal derivative contraction in (16) is bounded by $CN^8B^{-1}\|w\|_f$. Combining (20), (22), and (23) gives

$$
\|B^{3/2}e_j\|
\le C\left(N^8\sqrt{\mathcal W_{1j}}
+N^{21/4}\sqrt{\mathcal K_{wj}}\right)
\le CN^{39/4}\sqrt{\nu_j(R)}.
\tag{24}
$$

The diagonal compression in (13) has no derivative term, so (21) and the cubic bound give $\|J^*\mathcal R_vJ\|\le CN^{13/2}/B$. Together with the global Berry covector estimate $|A|\le CN^{14}/B$, this proves

$$
\|W(b)\|\le CN^{14}/B,
\qquad
\|BW\eta_j\|\le CN^{14}\sqrt{\nu_j(R)}.
\tag{25}
$$

The exact diagonal is retained in (3), even though (25) is enough to give the canonical source bound (6).

There is a stronger curvature refinement in [Projected line row](block-line-row.md#curvature-source) and [Block complement moment](block-complement-moment.md#diagonal-curvature). Both parts of $W$ vanish on internally commuting tuples, and the proved bound $\|W(b)\|\le CN^{45/2}\sqrt{\delta_b}/B^2$, combined with the actual weighted slow curvature expectation, gives $B^{7/4}W\eta_j\in L^2$. Thus the full canonical intrinsic source $e_j-W\eta_j$ has the $B^{3/2}$ weight as well. The complete canonical source in (6) retains the separate geometric limitation below.

## Localization source

The geometric part follows without a fast moment. Multiplication by $B$ commutes with $J^*$, and $B\le r$ on the slice. Contractivity, (9), (17), and the orbit estimate (8) therefore give

$$
\|B\kappa^{\rm geom}_j\|^2
\le\frac12\sum_\alpha\int
r^2\zeta(t_\alpha)^2|\nabla g_\alpha|^2
|\Psi_{\alpha j}|^2
\le CN^4\nu_j(R).
\tag{26}
$$

For the off-block cutoff, the commutator is supported in $1<t<2$. On that support $|\nabla t|\le CN^{3/2}$. The row norm after contracting the Clifford multiplier with $\chi$ is consequently at most

$$
CN^{3/2}\|\mathbf1_{\{t\ge1\}}\chi\|_f.
$$

No fermion-dimension factor is needed: the pointwise Clifford multiplier has norm $|\nabla t|/\sqrt2$, so its adjoint applied to $J$ has precisely the Gaussian tail bound. For $k=2,3$, the moment estimates yield

$$
\|\mathbf1_{\{t\ge1\}}\chi\|
\le\||t|^k\chi\|
\le C_k n_f^{k/2}\rho^k g^{-k/2}.
\tag{27}
$$

Thus the cutoff row is bounded by $CN^8/B$ for $k=2$, and by $CN^{45/4}/B^{3/2}$ for $k=3$. Apply these rows to the actual pre-cutoff vector $\widetilde u_{\alpha j}$ in (2), whose total squared norm is $M_{0j}\le\nu_j(R)$. This proves

$$
\|B\kappa^t_j\|\le CN^8\sqrt{\nu_j(R)},
\qquad
\|B^{3/2}\kappa^t_j\|\le CN^{45/4}\sqrt{\nu_j(R)}.
\tag{28}
$$

Equations (24)--(28) prove (5)--(6). They also give the useful unweighted effective-source bound

$$
\boxed{
\|\kappa^{\rm geom}_j+\kappa^t_j+e_j\|
\le C\left(\frac{N^2}R+
\frac{N^{45/4}}{R^{3/2}}\right)\sqrt{\nu_j(R)}.
}
\tag{29}
$$

The geometric source has only been assigned the weight $B$. Replacing $B$ by $B^{3/2}$ in (26) leaves a first-radius moment of the original state. The established complement moment does not control that retained-state term. For fixed rank the complete $B$-weighted canonical source tends to zero with $\nu_j(R)$, but increasing $R$ alone supplies no uniform-in-rank tail rate or smallness relative to a possibly much smaller retained norm.

## Domain and weak Hamiltonian equation

All first-order identities are initially identities on the smooth multiplied branch core. The exact remainder estimates and the bounded connection terms on $B\ge R/2$ extend them to the actual charge-form vectors. The branch cutoff vanishes before its spectral gap closes. Zero extension to the full slow coordinate space therefore includes no unrecorded boundary source. Each coefficient remains physical under this extension.

The canonical $D=\bigoplus_\alpha D_\alpha$ is self-adjoint on the physical slow space, and $D^2=H_s$. The sources in (6) are in $L^2$, so the distributional equations also identify $\eta_j\in D(D)$ through the adjoint characterization of a self-adjoint operator. No claim that $s_j\in D(D)$ or $\eta_j\in D(H_s)$ is needed.

For every $\varphi\in D(D)$, the coupled system gives the exact form identity

$$
\boxed{
\langle D\varphi,D\eta_0\rangle
-\varepsilon\langle\varphi,\eta_0\rangle
=\langle D\varphi,s_0\rangle
+\sqrt\varepsilon\,\langle\varphi,s_1\rangle.
}
\tag{30}
$$

The reverse equation exchanges $0$ and $1$. Give the form domain the norm $\|\varphi\|_{\mathcal G_\varepsilon}^2=\|D\varphi\|^2+\varepsilon\|\varphi\|^2$. Cauchy--Schwarz in the two terms of (30) proves (7). With the ordinary graph norm $\|\varphi\|_{\mathcal G_1}^2=\|D\varphi\|^2+\|\varphi\|^2$, it gives instead

$$
\|(H_s-\varepsilon)\eta_0\|_{\mathcal G_1^*}
\le\sqrt{\|s_0\|^2+\varepsilon\|s_1\|^2}.
\tag{31}
$$

This is the rigorous meaning of $(H_s-\varepsilon)\eta_0=Ds_0+\sqrt\varepsilon\,s_1$: the derivative of $s_0$ is a form-dual distribution, not an asserted $L^2$ source.

The effective equation admits the same interpretation. On a slightly larger ordered slow region, a gauge-invariant auxiliary cutoff extends $W$ to a bounded Hermitian multiplication operator with norm at most $CN^{14}/R$, agreeing with (3) on the coefficient support. Then $D_{\rm eff}=D+W$ is self-adjoint on $D(D)$. Applying (30) with $D_{\rm eff}$ and the sources in (29) gives a form-dual residual for $H_{\rm eff}=D_{\rm eff}^2$. This square is not identified with the canonical $H_s$; the diagonal $W$ remains part of the effective charge.

## Weighted weak source

Let $a(b)$ be a real gauge-invariant Lipschitz weight. On compact physical tests the canonical residual $r_0=(H_s-\varepsilon)\eta_0$ satisfies

$$
a r_0=D(as_0)-[D,a]s_0+\sqrt\varepsilon\,as_1,
\qquad [D,a]=-ic_v(\nabla a).
\tag{32}
$$

If $as_j\in L^2$ and $L=\operatorname{Lip}(a)$, the right side extends to the ordinary graph dual with

$$
\boxed{
\|a r_0\|_{\mathcal G_1^*}
\le\left[
\|as_0\|^2+
\left(\sqrt\varepsilon\,\|as_1\|
+\frac L{\sqrt2}\|s_0\|\right)^2
\right]^{1/2}.
}
\tag{33}
$$

This argument never assumes $a\eta_j\in L^2$ or $a\varphi\in D(D)$ for every graph-domain test. The identity starts on compact tests and its displayed bound defines the extension.

Both the all-slow radius $B$ and the orthonormal relative-center radius $|c|$ have Lipschitz constant one. Since $|c|\le B$, (5)--(6) imply (33) for either weight without a radius moment. Ordering also gives a useful reverse comparison. For block ranks $n$ and $N-n$, put $\mu=n(N-n)/N$. The difference of the two block means in the ordering axis is at least the spectral gap $g$, so

$$
|c|^2\ge\mu g^2,
\qquad
|c|\le B\le\frac{16N^{3/2}}{\sqrt\mu}|c|
\tag{34}
$$

on the root support. Thus the center and all-slow weights differ by an explicit polynomial factor there. Neither statement requires the internal radii to be small compared with the gap.

## Spectral meaning

Formula (7) has the exact spectral interpretation

$$
\int_0^\infty
\frac{(\lambda-\varepsilon)^2}{\lambda+\varepsilon}
\,d\mu_{\eta_0,H_s}(\lambda)
\le\|s_0\|^2+\|s_1\|^2.
\tag{35}
$$

For $0<a<1$, this implies

$$
\left\|\mathbf1_{\{|H_s-\varepsilon|\ge a\varepsilon\}}
\eta_0\right\|^2
\le\frac{2+a}{a^2\varepsilon}
\bigl(\|s_0\|^2+\|s_1\|^2\bigr).
\tag{36}
$$

For a mass window bounded above and below by positive multiples of $N^{-1}$, $R\gg N^{29/2}$ makes this bound $o(\nu_0(R)+\nu_1(R))$. It is an additive spectral-window estimate. Normalizing it requires a lower bound for the retained coefficient norm relative to those tails.

The slow Hamiltonian includes free relative centers and continuous internal low-energy spectra. Equations (35)--(36) therefore do not produce a spectral atom. The source is explicit and generally nonzero, the retained norm may vanish, and a sequence may escape spatially. The projected equation strengthens the earlier energy transfer while leaving exterior norm, localization-source control at stronger weights, and an eigenstate-versus-continuum argument as distinct remaining issues.

## Eleventh-batch continuation

[Physical reconstruction](block-reconstruction.md) proves a first-radius-moment bound for the difference between the actual state and its synthesized coefficients. The [frame equation](block-frame-connection.md) consequently writes the angular source as $K\eta$ plus a three-halves-weighted residual. This retains a nonlocal cross-chart operator whose symmetry and compatibility with the selected charges remain to be proved; it is not a zero-source equation. The [dilation identity](block-dilation-frame.md) separately controls the compression error by the discarded fast component.

The [ordered-block Schur construction](block-schur.md) supplies a local Hamiltonian complement inverse with the entire internal energy and diagonal retained. The [threshold-division analysis](threshold-division.md) shows why a three-halves source weight and the paired equation alone cannot give a first center moment at an internal threshold, even for continuous internal spectra. The actual BFSS support and source correlations remain possible additional input.
