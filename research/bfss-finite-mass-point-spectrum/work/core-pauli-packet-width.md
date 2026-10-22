# Actual packet width around the Pauli family

## Result

The balanced Pauli fiber cannot be promoted to an actual small-energy packet by localization in a shrinking neighborhood of its color and spatial orbit. This obstruction uses ordinary spatial uncertainty and retains every fermion occupation, including the allowed $O(N)$ fast excitations and the entire central Fock factor.

Use the original Hamiltonian and native domain,

$$
d=N^2-1,\qquad h=d^{-1},\qquad
L=-h^2\Delta+2\Phi+2U,\qquad
\mathsf A=L/h,\qquad B=\Phi+2U.
\tag{1}
$$

Let $\psi=\psi_N$ be normalized, supported in the existing bounded cap, and satisfy

$$
q_{\mathsf A}[\psi]=o(1),\qquad
\|B\psi\|=O(\sqrt h).
\tag{2}
$$

Write $y=(y_1,\ldots,y_9)$, with spatial projections acting on its nine entries, and define its distance from spatial rank at most two by

$$
\mathfrak d_2(y)
=\min_{\substack{P=P^*=P^2\\\operatorname{rank}P=2}}
|(I-P)y|.
\tag{3}
$$

Equivalently, $\mathfrak d_2^2$ is the sum of the seven smallest eigenvalues of the $9\times9$ Gram matrix $(\langle y_i,y_j\rangle)$. The principal conclusion is

$$
\boxed{
\liminf_{N\to\infty}
\left(
\|\mathfrak d_2\psi\|^2\,
2\langle\psi,U\psi\rangle
\right)\ge\frac{49}{4}.
}
\tag{4}
$$

In particular, on the proposed balanced radius-two branch, where $\langle U\rangle\to4$,

$$
\boxed{\liminf\|\mathfrak d_2\psi\|^2\ge\frac{49}{32}.}
\tag{5}
$$

The distance in (3) already minimizes over all spatial two-planes. Every color and spatial rotation of the Pauli seed has spatial rank two, so its distance is at least $\mathfrak d_2$. Equation (5) therefore excludes concentration near the complete rotated Pauli family, rather than only near one fixed representative.

There is also an operator-norm formulation. Let $\mathcal P_N$ be the complete color and spatial orbit of the balanced seed with $x=2$, and let $\nu_0=4/\sqrt N$ be its nonzero one-particle Yukawa frequency. Define

$$
\epsilon_N(y)
=\frac1{\nu_0}\inf_{z\in\mathcal P_N}
\|\mathcal A(y-z)\|_{\rm op}.
\tag{6}
$$

Under the same $\langle U\rangle\to4$ hypothesis,

$$
\boxed{\liminf\|\epsilon_N\psi\|^2\ge\frac{49}{256},
\qquad \liminf\|\epsilon_N\psi\|\ge\frac7{16}.}
\tag{7}
$$

Thus a relative one-particle perturbation tending to zero cannot support (2). This is a packet-width obstruction, not a proof excluding broader noncommuting packets. It does not construct an eigenstate or settle the finite-mass point-spectrum question. These seventy-seventh-batch derivations are pending independent review.

## Exact kinetic identity

Set

$$
T[\psi]=\|h\nabla\psi\|^2.
$$

The original quadratic form gives, without an approximation,

$$
\boxed{
T[\psi]
=2\langle\psi,U\psi\rangle
-2\langle\psi,B\psi\rangle
+h q_{\mathsf A}[\psi].
}
\tag{8}
$$

The $B$ expectation is real. On the bounded cap, (2) implies

$$
T[\psi]=2\langle\psi,U\psi\rangle+O(\sqrt h)+o(h).
\tag{9}
$$

No individual supercharge domain or fermion occupation estimate is needed. The statement uses the same global or native Dirichlet form as the actual packet.

## A fixed spatial plane

First fix a spatial two-plane and rotate coordinates so that its spectator coordinates are $y_3,\ldots,y_9$. Put

$$
M_{\rm sp}[\psi]=\sum_{j=3}^9\|y_j\psi\|^2,\qquad
T_{\rm sp}[\psi]=\sum_{j=3}^9\|h\nabla_{y_j}\psi\|^2.
\tag{10}
$$

For a compact native core vector, integration by parts in the $7d$ spectator coordinates gives

$$
2\operatorname{Re}\sum_{j=3}^9
\langle y_j\psi,h\nabla_{y_j}\psi\rangle
=-7dh\,\|\psi\|^2=-7\|\psi\|^2.
$$

Cauchy--Schwarz therefore proves the homogeneous inequality

$$
\boxed{
M_{\rm sp}[\psi]\,T_{\rm sp}[\psi]
\ge\frac{49}{4}\|\psi\|^4.
}
\tag{11}
$$

The same inequality holds for Hilbert-space-valued fermion sections and passes through the native form closure. In particular $T_{\rm sp}\le T$, so (8) immediately bounds localization near any fixed two-plane.

The coefficient does not shrink with rank: the number of localized coordinates is $7d$, while their semiclassical scale is $h=d^{-1}$.

## Minimizing over the spatial plane

Differentiating an optimizing spectral projection is unnecessary. The following finite partition also covers Gram matrices with a degenerate second or third eigenvalue.

For $0<\eta<1$, choose an operator-norm $\eta$-net $\{P_\ell\}_{\ell=1}^{m_\eta}$ in $\operatorname{Gr}(2,9)$, with

$$
m_\eta\le C\eta^{-14}.
\tag{12}
$$

The exponent is the fixed real dimension of this compact Grassmannian; bounded graph charts have fourteen coordinates. Set

$$
r_\ell(y)=|(I-P_\ell)y|,\qquad
r_*(y)=\min_\ell r_\ell(y).
$$

All these functions are gauge invariant and Lipschitz, with Lipschitz constant at most one. On $|y|\le\rho$,

$$
\mathfrak d_2(y)\le r_*(y)
\le\mathfrak d_2(y)+\eta\rho.
\tag{13}
$$

Choose a smooth nonnegative function $f$ equal to one near zero and zero on $[1,\infty)$. Define

$$
w_\ell(y)=f\!\left(\frac{r_\ell(y)-r_*(y)}{\eta}\right),
\qquad
\chi_\ell=\frac{w_\ell}{(\sum_jw_j^2)^{1/2}}.
\tag{14}
$$

At least one $w_\ell$ equals one. The multipliers obey

$$
\sum_\ell\chi_\ell^2=1,\qquad
\sum_\ell|\nabla\chi_\ell|^2\le C\eta^{-16}
\tag{15}
$$

almost everywhere. This estimate permits all overlaps: it uses $m_\eta$ times the $C\eta^{-2}$ squared derivative bound. On the support of $\chi_\ell$,

$$
r_\ell\le\mathfrak d_2+\eta(\rho+1).
\tag{16}
$$

Lipschitz scalar multiplication preserves the local native form domain. In particular no second derivative of $r_*$ is used.

Apply (11) to $z_\ell=\chi_\ell\psi$, with spectator plane $P_\ell$. Let

$$
M_\ell=\|r_\ell z_\ell\|^2,\qquad
T_\ell=\|h\nabla z_\ell\|^2,\qquad
n_\ell=\|z_\ell\|.
$$

Then $M_\ell T_\ell\ge49n_\ell^4/4$. Summing its square root and applying Cauchy--Schwarz once more yields

$$
\left(\sum_\ell M_\ell\right)
\left(\sum_\ell T_\ell\right)
\ge\frac{49}{4}\left(\sum_\ell n_\ell^2\right)^2
=\frac{49}{4}.
\tag{17}
$$

The scalar IMS identity is exact at the original kinetic scale:

$$
\sum_\ell T_\ell
=T[\psi]+h^2\int\sum_\ell|\nabla\chi_\ell|^2|\psi|^2
\le T[\psi]+Ch^2\eta^{-16}.
\tag{18}
$$

Meanwhile, (16) gives

$$
\sum_\ell M_\ell
\le\bigl(\|\mathfrak d_2\psi\|+C\eta\bigr)^2.
$$

Consequently the finite-$N$ packet estimate is

$$
\boxed{
\bigl(\|\mathfrak d_2\psi\|+C\eta\bigr)^2
\bigl(T[\psi]+Ch^2\eta^{-16}\bigr)
\ge\frac{49}{4}.
}
\tag{19}
$$

Taking, for example, $\eta=h^{1/32}$ makes both errors vanish. Combining with (9) proves (4). At this choice the normalized IMS cost $h\eta^{-16}$ also tends to zero, although (19) itself only requires the original kinetic cost in (18).

This proof permits a changing spatial plane across the support of the packet. It does not assume that one fixed chart captures a positive fraction of its mass.

## Relative one-particle width

For any displacement $\zeta$ in the complete nine-matrix coordinate space, the Clifford trace and adjoint Casimir give

$$
\|\mathcal A(\zeta)\|_{\rm HS}^2=32N|\zeta|^2.
\tag{20}
$$

The real one-particle dimension is $16d$, so

$$
\|\mathcal A(\zeta)\|_{\rm op}^2
\ge\frac{2N}{d}|\zeta|^2.
\tag{21}
$$

For the radius-two Pauli frequency $\nu_0^2=16/N$, taking the infimum over the complete family gives

$$
\epsilon_N(y)^2
\ge\frac{N^2}{8d}\operatorname{dist}(y,\mathcal P_N)^2
\ge\frac{N^2}{8d}\mathfrak d_2(y)^2.
\tag{22}
$$

Equations (5) and (22) prove (7). This implication concerns relative perturbations tending to zero. An order-one relative operator-norm neighborhood can contain order-one Hilbert--Schmidt displacement, as in random-matrix scaling, and is not excluded merely by (21).

## Angular refinement

The accepted actual radial source gives a somewhat stronger bound. This subsection additionally assumes the radial half-density estimate used in [the directional current theorem](core-directional-gauge-current.md). Write $x=|y|$, $D=9d$, $\widehat\psi=x^{D/2}\psi$, and

$$
K_S=\|h\nabla_S\widehat\psi\|^2
=2\langle Ux^2\rangle-\frac{81}{4}+o(1).
\tag{23}
$$

For a fixed spatial two-plane, put $t=|(I-P)\omega|^2$, $\omega=y/x$, and $V=\frac12\nabla_St$. On $S^{D-1}$,

$$
\operatorname{div}_SV=7d-9dt,\qquad
|V|^2=t(1-t).
$$

Integration by parts gives the exact fixed-plane inequality

$$
\frac{(7-9\langle t\rangle)^2}{4}
\le \langle t(1-t)\rangle K_S.
\tag{24}
$$

The optimizing-plane version follows from the same partition (14). Apply the divergence identity to each $\chi_\ell\widehat\psi$ and its fixed plane $P_\ell$, sum the identities before Cauchy--Schwarz, and use angular IMS. On the annulus $x\ge x_->0$, the corresponding $t_\ell$ differs from

$$
t_2=\mathfrak d_2(y)^2/x^2
$$

by at most $C\eta$ wherever $\chi_\ell\ne0$. Thus (24) holds asymptotically with $t_2$ in place of $t$, with an additional $o(1)$ at $\eta=h^{1/32}$.

If $x^2\to4$ and $U\to4$ in the actual observations, then $K_S\to47/4$. With $\mu=\langle t_2\rangle$ and Jensen's inequality,

$$
128\mu^2-173\mu+49\le o(1).
$$

Therefore

$$
\boxed{
\liminf\|\mathfrak d_2\psi\|^2
\ge\frac{173-\sqrt{4841}}{64}
\approx1.61597976.
}
\tag{25}
$$

Unlike the exact-sea Born metric, this refinement requires no exact fast-vacuum condition or control of the annihilator residual.

## Consequence for a local sea packet

The [spatial sea calculation](core-yukawa-sea-spatial-cost.md) leaves positive angular budget after the pointwise forced fermionic derivative. Equations (4)--(7) identify an additional obstruction to using that budget in a perturbative construction: a normalized actual packet cannot remain at vanishing displacement from the two-direction geometry.

For example, a scalar Gaussian with variance $\sigma_N^2$ in each of the $7d$ spectator coordinates has

$$
M_{\rm sp}=7d\,\sigma_N^2,\qquad
T_{\rm sp}=\frac{7d\,h^2}{4\sigma_N^2}.
$$

At kinetic budget $T\to8$, it must satisfy

$$
\sigma_N^2\ge\frac7{32}h+o(h),\qquad
M_{\rm sp}\ge\frac{49}{32}+o(1).
$$

Thus the per-coordinate Gaussian width is at least of order $N^{-1}$, while its total spectator displacement remains order one. A Taylor or Born--Oppenheimer approximation that requires relative one-particle displacement tending to zero cannot control such a packet.

An order-one neighborhood may still permit a broader construction. The present argument does not control its changing Yukawa spectrum, central dynamics, derivative residual, or complete supercharge equations. It therefore supplies a quantitative failure of the shrinking-neighborhood route, not a replacement low-energy packet.

## Provenance

The original kinetic form, actual $B$ bound, bounded cap, and optional radial source are accepted inputs from the linked local notes. The new arguments are the spectator uncertainty estimate, the global Grassmann finite-net localization with its explicit IMS cost, and the resulting Pauli-family and relative one-particle width bounds. One reused targeted helper derived the fixed-plane sphere identity; the optimizing-plane transfer uses the new partition proof above.

The unit ENTRY was reread in full. Every fermion mode and both fermion parities remain present; no occupation cutoff or central vacuum is imposed. No external source, other research unit, partner material, forum action, metadata edit, or git action was used. Only this note was written.
