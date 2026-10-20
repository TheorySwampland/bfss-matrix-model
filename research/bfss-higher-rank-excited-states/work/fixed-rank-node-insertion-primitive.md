# Fixed-rank node insertion primitive

Date: 2026-10-20. Batch: 066. Status: explicit compactification of a separated model-energy insertion error in its own node variables, with exact ground annihilation and a smooth family in the complete spectator energy. A parameter-dependent product-current estimate is proved for these compactified kernels. Physical transport of their finite ancestor lifts uses the grouped path and known-image estimates separately. The unit [ENTRY](../ENTRY.md) was read in full. This deduction awaits independent review.

The input is the actual separated insertion estimate in [charge regularity reduction](fixed-rank-charge-regularity-reduction.md), including its spectator-uniform graph tail. The compactification uses the same cone and finite-propagation mechanism as [homogeneous model-energy insertion](homogeneous-model-energy-insertion.md), but keeps the old spectator spectral parameter throughout. The actual ground-annihilating cutoff and its endpoint algebra are from [primitive current tree](fixed-rank-primitive-current-tree.md). The path projections remain grouped as in [ground-path transport](fixed-rank-ground-path-transport.md).

## Stopped insertion

At one active node let \(h=q^2\), \(p=1-\Pi_0(h)\), and let \(L\) be its actual cut extraction. Its complete model Hamiltonian is \(k=s^2\), and \(r\) is the new free-center radius of this extraction. Every old spectator is retained in a nonnegative Hamiltonian \(H_{\mathrm{sp}}\). In its spectral representation write

$$
\lambda\ge0,\qquad
s_\lambda=(h+\lambda)^{1/2},\qquad
g_\lambda=g(h+\lambda),\qquad
f_\lambda=f(k+\lambda).
\tag{1}
$$

The input function \(g\) has nonnegative support in \([0,a]\), and \(f=1\) on \([0,b]\), with \(b>a\). Thus only \(0\le\lambda\le a\) contributes. Constants below are uniform on that closed interval, including \(\lambda=0\).

Let \(\mathfrak b\) be the complete unfiltered remainder in the selected child, tensored with the identity on this extraction's new center and unchanged children. It can also be the finite sum of such remainders. Its relevant properties are

$$
|\mathfrak b[x,y]|\le C\|sx\|\,\|sy\|,
\qquad [\mathfrak b,\theta(r)]=0 .
\tag{2}
$$

All child ground compressions already present in \(\mathfrak b\) remain in their actual places.

The node insertion error is the physical form

$$
\mathcal E_\lambda
=g_\lambda p
L^*(\mathfrak b-f_\lambda\mathfrak b f_\lambda)L
pg_\lambda .
\tag{3}
$$

For a recursive insertion, stop the first high-energy error at this node and retain the whole unfiltered child remainder \(\mathfrak b\) in (3). Continue expanding and inserting filters only in the low-energy branch. The exact identity
\[
\mathfrak b[x,y]-\mathfrak b[f_\lambda x,f_\lambda y]
=\mathfrak b[(1-f_\lambda)x,y]
+\mathfrak b[f_\lambda x,(1-f_\lambda)y]
\]
shows that this produces a finite sum over the finite rank tree. It avoids placing already nonlocal descendant filters inside the object being compactified at the stopped node.

The first-current and finite raw-kernel construction imply that, on a compact set in all variables of this node model, \(\mathfrak b\) has a fixed finite distributional order and polynomial local kernel bounds. Its finite-rank ground factors have the same local Sobolev bounds by the recorded physical equation and finite kernel expansion. This is only a local assertion; no unfiltered global graph-to-\(L^2\) bound for \(\mathfrak b\) is used.

## First cutoff

For a homogeneous input write

$$
x_\lambda=Lpg_\lambda s_\lambda^{-1}u .
\tag{4}
$$

The actual extraction and separated insertion estimates give

$$
\begin{aligned}
\|sx_\lambda\|+\|r^{-1}x_\lambda\|&\le C\|u\|,\\
\|(1-f_\lambda)x_\lambda\|_{D(s)}
&\le C\|u\|,\\
\|\chi_R(1-f_\lambda)x_\lambda\|_{D(s)}
&\le CR^{-1}\|u\|.
\end{aligned}
\tag{5}
$$

Here \(\chi_R\) is exterior in \(r\), and the constants are uniform in \(\lambda\). The old spectator energy is never estimated by an ordinary spectator gradient.

Choose an interior cutoff \(\theta_R(r)\), equal to one below \(R\) and zero above \(2R\). Since \(\mathfrak b\) acts internally and commutes with \(\theta_R\), the difference between (3) and the pairing with \(\theta_R\) in both model slots has relative norm \(O(R^{-1})\). For example,

$$
\begin{aligned}
&\mathfrak b[(1-f_\lambda)x_\lambda,y_\lambda]
-\mathfrak b[\theta_R(1-f_\lambda)x_\lambda,
\theta_Ry_\lambda]\\
&\qquad=
\mathfrak b[(1-\theta_R^2)(1-f_\lambda)x_\lambda,y_\lambda].
\end{aligned}
\tag{6}
$$

The first slot has the graph tail in (5), and the second has bounded charge norm. The other term in the exact difference is treated on its high-energy slot. The cutoff graph commutator costs \(R^{-1}\) and is covered by the ordinary part of (5). There is no derivative of the unknown input beyond its homogeneous energy.

This cutoff concerns the new center of this node. It does not cut any old spectator coordinate.

## Actual compact kernel

Let \(\varrho\) denote the total radius of the retained model variables belonging to the current node, including all its children and its new centers. Choose

$$
M=R^2,\qquad N=R^4,\qquad
A_R=\eta_M(\varrho)\theta_R(r),
\tag{7}
$$

where \(\eta_M\) is an interior scalar cutoff. Let \(\zeta_N\) be an interior cutoff in the original physical coordinates of this node. Fixed sufficiently large multiplicative constants in \(M,N\) are understood. Define, before the physical ground projection and input energy filter,

$$
\boxed{
e_{R,\lambda}
=\zeta_N L^*
\left(
A_R\mathfrak b A_R
-f_\lambda A_R\mathfrak b A_Rf_\lambda
\right)L\zeta_N .
}
\tag{8}
$$

This is a Hermitian kernel when \(\mathfrak b\) is Hermitian. Both physical endpoints of (8) are in the node ball of radius \(2N\). Old spectators remain spectral parameters rather than spatially cut variables.

There are two genuine localization steps behind (8).

First, before any model filter, the actual extraction has cone support \(\varrho\le Cr\). Therefore
\((1-\eta_M)\theta_Rx_\lambda=0\)
for \(M\gg R\). For the filtered slot, the support
\(\{\varrho\gtrsim M,\ r\le2R\}\)
is separated from the entire incoming extraction cone. If an incoming center radius \(r'\) is much smaller than \(\varrho\), separation follows from its cone bound. If \(r'\) is comparable to or larger than \(\varrho\), separation follows from \(r'\gg r\).

Finite propagation for the model first-order charge consequently gives, for every prescribed \(J\),

$$
\|(1-\eta_M)\theta_Rf_\lambda x_\lambda\|_{D(s)}
\le C_JM^{-J}\|u\|.
\tag{9}
$$

The missing ordinary norm of \(x_\lambda\) is handled explicitly: decompose its incoming cone and the target into dyadic shells. The input shell norm costs at most \(Cr'\|u\|\) by \(r^{-1}x_\lambda\) in (5). The separation is comparable to the larger shell radius. The arbitrarily decaying off-support bound for \(f(k+\lambda)\), also with one output charge, absorbs this one missing radius and the shell sums. A change of the chosen propagation exponent gives the displayed \(J\).

Second, after \(A_R\) the model endpoints are in \(\varrho\le2M\). Physical input outside \(\zeta_N\) has retained center radius comparable to its physical radius, by the cut extraction cone. For \(N\gg M\), the identity model term has zero such contribution, while a model-filtered contribution is separated by order \(N\). The same dyadic argument proves

$$
\|A_Rf_\lambda L(1-\zeta_N)
pg_\lambda s_\lambda^{-1}\|_{D(s)}
\le C_JN^{-J}\|u\|.
\tag{10}
$$

The cutoff is placed after \(p\), exactly as written. No assertion is made that \(\zeta_Np\) preserves the ground complement. The weighted input estimate in this argument follows from the original inverse-charge vector and its local Hardy mass bound; it does not apply the ground-compressed extraction theorem to a newly truncated vector without checking its ground block.

Equations (9)--(10) hold uniformly for the shifted smooth filter family. The same argument applies to every fixed finite number of derivatives of \(f(k+\lambda)\). Combining them with (6) proves

$$
\boxed{
\sup_{\lambda\ge0}
\left\|
s_\lambda^{-1}
\left(
\mathcal E_\lambda-g_\lambda p e_{R,\lambda}pg_\lambda
\right)s_\lambda^{-1}
\right\|
\le CR^{-1}.
}
\tag{11}
$$

The inverse energy roots in (11) are not differentiated in \(\lambda\).

## Polynomial family

The kernel (8) has finite differential order plus smooth-kernel pieces. Its order is bounded independently of \(R\). The terms without \(f_\lambda\) retain the fixed local distributional order of the actual current. The terms containing \(f_\lambda\) are smoothing between their compact slots.

For clarity, this smoothing statement can be checked without a global ordinary derivative estimate. Every power \((1+k)^j f(k+\lambda)\) is uniformly bounded. Local elliptic estimates on the compact model balls, and their dual versions on compact input distributions, give the required fixed Sobolev mapping orders. Their constants are polynomial in \(M,N\), since the BFSS coefficients have polynomial growth. The known cut extraction kernels have polynomial local derivative bounds, as do all localized ground factors of \(\mathfrak b\).

Consequently there are a fixed integer \(m\) and a polynomial exponent \(M_0\) such that, for \(0\le\nu\le4\),

$$
\begin{aligned}
\|\partial_\lambda^\nu e_{R,\lambda}u\|
+\|(\partial_\lambda^\nu e_{R,\lambda})^*u\|
&\le CR^{M_0}\|\widetilde\zeta_Nu\|_{H^m},\\
\|\rho\,\partial_\lambda^\nu e_{R,\lambda}\Pi_0(h)\|
&\le CR^{M_0}.
\end{aligned}
\tag{12}
$$

The same conclusion holds for any other fixed finite number of parameter derivatives. Four is sufficient for the product estimate below. It is important that these are derivatives of the compact kernel, not derivatives of \((h+\lambda)^{-1/2}\).

Multiply \(e_{R,\lambda}\) by a smooth parameter cutoff equal to one on \([0,a]\), with fixed compact support in a slightly larger interval. This does not alter (11), because \(g_\lambda=0\) when \(\lambda>a\). It gives a globally smooth compact parameter family for the next step.

## Exact ground annihilation

Let \(C_\ell\) be the compact ground-annihilating cutoff of the primitive-current construction:

$$
C_\ell
=\chi_\ell-\chi_\ell\Pi
(\Pi\chi_\ell\Pi)^{-1}\Pi\chi_\ell,
\qquad C_\ell=pC_\ell p.
\tag{13}
$$

It acts only on the current physical node. All old spectators remain complete. Its homogeneous bounds are uniform in the shift:

$$
\sup_{\lambda\ge0}
\left(
\|s_\lambda C_\ell s_\lambda^{-1}\|
+\|s_\lambda^{-1}C_\ell s_\lambda\|
\right)\le C .
\tag{14}
$$

Choose \(\ell\) larger than a fixed multiple of \(N\), so that \(e_{R,\lambda}\chi_\ell=e_{R,\lambda}\). The exact compact-endpoint identity is

$$
e_{R,\lambda}(p-C_\ell)p
=e_{R,\lambda}\Pi
(\Pi\chi_\ell\Pi)^{-1}\Pi\chi_\ell p .
\tag{15}
$$

For any fixed \(1<s<5/2\), ground moments and Hardy give

$$
\begin{aligned}
\|\Pi\chi_\ell p g_\lambda s_\lambda^{-1}\|
&\le C_s\ell^{1-s},\\
\|s_\lambda^{-1}g_\lambda p e_{R,\lambda}\Pi\|
&\le CR^{M_0}.
\end{aligned}
\tag{16}
$$

For the first bound, factor through
\(\Pi(\chi_\ell-1)p h^{-1/2}\)
and \(h^{1/2}g_\lambda s_\lambda^{-1}\); the latter is bounded uniformly down to \(\lambda=0\). For the second, use the second line of (12) and \(h^{-1/2}p\rho^{-1}\in\mathcal B\). The ground projection has not been commuted through a spatial cutoff.

Apply (15) at both endpoints, using (14) for the other \(C_\ell\). Together with (11), this yields

$$
\sup_\lambda
\left\|
s_\lambda^{-1}
\left(
\mathcal E_\lambda
-g_\lambda C_\ell e_{R,\lambda}C_\ell g_\lambda
\right)s_\lambda^{-1}
\right\|
\le C\left(R^{-1}+R^{M_0}\ell^{1-s}\right).
\tag{17}
$$

Increase \(M_0\) if necessary so that \(4(s-1)/(M_0+1)<1\). Take

$$
R=\ell^{(s-1)/(M_0+1)},\qquad
\epsilon=\frac{s-1}{M_0+1}>0,\qquad
\kappa_{\ell,\lambda}
=C_\ell e_{R,\lambda}C_\ell .
\tag{18}
$$

Then \(N=R^4=o(\ell)\), so the endpoint margin required in (15) holds. We have obtained the actual primitive family

$$
\boxed{
\begin{gathered}
\kappa_{\ell,\lambda}=p\kappa_{\ell,\lambda}p,\qquad
\operatorname{supp}\kappa_{\ell,\lambda}
\subset\{\rho,\rho'\le2\ell\},\\
\sup_\lambda
\|s_\lambda^{-1}
(\mathcal E_\lambda-g_\lambda\kappa_{\ell,\lambda}g_\lambda)
s_\lambda^{-1}\|
\le C\ell^{-\epsilon}.
\end{gathered}
}
\tag{19}
$$

The kernels and their first four parameter derivatives satisfy fixed-order local graph bounds polynomial in \(\ell\). Their compact ground subtraction is included in those kernels. The inverse finite ground matrix in (13) is uniformly bounded for large \(\ell\); local ground Sobolev estimates give its polynomial kernel bounds.

Thus the node error has been compactified before the outside physical energy filters. Neither an uncut ground vector nor a filtered vector was declared compactly supported.

## Parameter-dependent product orbit

Let \(H_s=Q_s^2\) be any complete spectator product, with unfiltered even generator \(b\) and actual charge first current

$$
i[Q_s,b]=Q_s+Q_sR_sQ_s,\qquad R_s\in\mathcal B.
\tag{20}
$$

Let \(a\) be the active unfiltered projected generator, \(K=h+H_s\), \(D=a+b\), and choose \(F=1\) on the support of \(g\). Put

$$
A=\overline{F(K)DF(K)},\qquad
\mathcal C_\ell=g(K)\kappa_{\ell,H_s}g(K).
\tag{21}
$$

The notation \(\kappa_{\ell,H_s}\) means the operator-valued spectral integral in the spectator energy. It keeps every spectator spectral component; it is not a replacement by a fixed spectral fiber.

The active commutator is handled fiberwise. The compact kernel, exact \(p\) at both endpoints, upper total-energy support, and local ellipticity give the polynomial weighted image bounds used in the nonparametric product theorem. The raw mixed bound \(h^{-1/2}a\rho^{-1}\in\mathcal B\) therefore controls \([a,\mathcal C_\ell]\) relatively. The two terms in which \(b\) differentiates an outside \(g(K)\) are controlled by the same first-current spectral calculus and local graph bounds.

It remains to control \(g(K)[b,\kappa_{\ell,H_s}]g(K)\); this term cannot be set to zero. Choose a fixed active energy function \(\psi\) equal to one on the active spectral support allowed by \(g(K)\), and define

$$
M_\ell(t)
=\psi(h)\kappa_{\ell,t^2}\psi(h).
\tag{22}
$$

The parameter cutoff makes \(M_\ell\) compactly supported in \(t\). Local ellipticity, the exact ground annihilation, and Hardy imply polynomial bounds for its first four \(t\)-derivatives in each of the norms

$$
\|M_\ell(t)\|,\qquad
\|h^{-1/2}pM_\ell(t)\|,\qquad
\|M_\ell(t)ph^{-1/2}\|.
\tag{23}
$$

Thus its operator-valued Fourier transform has

$$
\int_{\mathbb R}|\tau|
\left(
\|\widehat M_\ell(\tau)\|
+\|h^{-1/2}p\widehat M_\ell(\tau)\|
+\|\widehat M_\ell(\tau)ph^{-1/2}\|
\right)d\tau
\le C(1+\ell)^M .
\tag{24}
$$

Integrating by parts four times proves the integrable Fourier tail; compact \(t\)-support handles bounded \(\tau\).

The Fourier-Duhamel identity for \([b,M_\ell(Q_s)]\) inserts the two terms \(Q_s\) and \(Q_sR_sQ_s\) from (20). The quadratic term has both inverse-energy endpoints paid by its displayed charges. In the relative norm its integrand is bounded by

$$
\|\Sigma^{-1}Q_sg(K)\|\,
\|\widehat M_\ell(\tau)\|\,
\|R_s\|\,
\|Q_sg(K)\Sigma^{-1}\|
\le C\|\widehat M_\ell(\tau)\|.
\tag{25}
$$

The spectator propagators are unitary and commute with the active Fourier coefficient. For the linear term, one charge pays one endpoint and active ground annihilation pays the other:

$$
(\Sigma^{-1}g(K)h^{1/2}p)
(h^{-1/2}p\widehat M_\ell(\tau))
(Q_sg(K)\Sigma^{-1}).
\tag{26}
$$

Both outside factors are bounded. The Duhamel integration contributes at most \(|\tau|\). Equation (24) proves

$$
\boxed{
\|\Sigma^{-1}g(K)[b,\kappa_{\ell,H_s}]
g(K)\Sigma^{-1}\|
\le C(1+\ell)^M .
}
\tag{27}
$$

This proof does not differentiate an inverse energy in the spectator parameter, and it does not assume \([b,\kappa_{\ell,H_s}]=0\).

Combining the active, outside-filter, and parameter terms, then using the exact plateau identity
\([A,\mathcal C_\ell]=F(K)[D,\mathcal C_\ell]F(K)\),
gives

$$
\|\Sigma^{-1}[A,\mathcal C_\ell]\Sigma^{-1}\|
\le C(1+\ell)^M .
\tag{28}
$$

The actual filtered product group is bounded on its homogeneous space by the first current. Equations (19) and (28) therefore give a positive relative Hölder exponent for the complete stopped node error, by optimizing
\(\ell^{-\epsilon}+|t|\ell^M\).
This is the parameter-family extension required for insertion primitives.

## Filter commutator in a path

One inverse energy suffices for the spectral terms in the grouped path telescoping. For the complete product charge \(Q^2=K\), suppose
\(i[Q,D]=Q+QRQ\)
is the actual unfiltered first-current identity. With \(R_z=(Q-z)^{-1}\), multiplying the charge-resolvent commutator on the left by \(\Sigma^{-1}\) leaves only bounded factors:

$$
\Sigma^{-1}R_zQR_z=\operatorname{sgn}(Q)R_z^2,\qquad
\Sigma^{-1}R_zQRQR_z
=\operatorname{sgn}(Q)R_zRQR_z .
\tag{29}
$$

The repeated \(R\) in the second expression denotes the bounded first-current remainder, whereas \(R_z\) is the charge resolvent. Almost-analytic integration for \(t\mapsto g(t^2)\) proves

$$
\boxed{
\Sigma^{-1}[D,g(K)]\in\mathcal B,\qquad
[D,g(K)]\Sigma^{-1}\in\mathcal B .
}
\tag{30}
$$

These are sufficient on the ordinary known images produced by each explicit intermediate total-energy filter. No homogeneous orbit for the unfiltered \(D\), or same-filter intertwining identity, is required.

## Finite ancestor assembly

The construction is applied at each first high-energy node of the finite recursion. Its compactified error stops at that node and is treated as a new active primitive family \(\kappa_{\ell,H_{\mathrm{sp}}}\). Every upward edge retains
\(P_{\mathrm{up}}J P_{\mathrm{down}}\)
and has an explicit total-energy filter on its known output, with the nested plateaus used in (21). The projections commute with those total filters exactly.

The homogeneous path identifications transfer the power tail in (19) to the original parent without localizing old spectators. The per-node upper filters make every known intermediate image ordinary bounded with polynomial local graph norms. The actual image comparison for these compact primitive families, together with (28) and the one-inverse filter terms (30), then gives a polynomial relative commutator for each finite ancestor lift. Optimizing against the transferred tail yields its relative Hölder modulus.

This last paragraph uses the actual physical image-transport estimate; it is not a substitute for proving that estimate. What is completed here is the insertion-error interface: an explicit compact kernel, its quantitative homogeneous approximation, exact node ground annihilation, four parameter derivatives, the nontrivial parameter-product commutator, and the filter-commutator bound needed in the path. No intermediate projection or complete spectator has been discarded.
