# Deep zero-child localization

Date: 2026-10-16. Batch: 050. Status: an exact-product spectral localization estimate for the unrestricted SU(3) zero-child branch, and a small relative bound for the complete real SU(4) outer interaction on that deep branch. The unit [entry](../ENTRY.md) was read in full. These deductions await independent review. Neither statement replaces the positive-child-threshold problem by a zero-energy estimate.

## Exact child and product

Write

$$
h=H_3^{\rm phys},\qquad
P=1-\Pi_0(h),\qquad
\beta=(1+|B|^2)^{1/2},\qquad
K=h+T_y,\qquad T_y=-\tfrac12\Delta_y,\quad y\in\mathbb R^9.
\tag{1}
$$

The complete physical SU(3) Hilbert space and complete outer Clifford module remain in (1). The ground projection is the actual projection of the child Hamiltonian. It commutes with the child supercharges and with every outer operator. No positive child point state or continuous angular type is removed.

The [all-rank zero Green estimate](all-rank-zero-green.md), equations (4) and (23), gives

$$
\|\beta^{-1}Pu\|\le C\|h^{1/2}Pu\|,
\qquad
\|h^{-1/2}P\beta^{-1}\|\le C.
\tag{2}
$$

Inverse powers in (2) have their bounded-extension meaning. The [SU(3) zero-uniform resolvent](su3-zero-uniform-lap.md) supplies numbers $\delta_0>0$ and $C_0$ such that

$$
\sup_{|\operatorname{Re}z|\le\delta_0,\ 0<|\operatorname{Im}z|\le1}
\|\beta^{-1}P(h-z)^{-1}P\beta^{-1}\|\le C_0.
\tag{3}
$$

Both inputs have no ordinary-angular restriction.

## Total-energy window near the zero-child branch

Fix a real smooth $0\le\omega\le1$, supported in $(-1,1)$, and choose $0<\delta<\delta_0/4$. For each total energy $E\ge0$, define the exact outer-momentum cutoff

$$
\Omega_E=\omega((T_y-E)/\delta).
\tag{4}
$$

This cutoff commutes with $K$, $P$, and $\beta$. It is not assigned support in the outer position variable. For $|\operatorname{Re}z-E|\le\delta$, the outer Fourier representation gives

$$
\beta^{-1}P\Omega_E(K-z)^{-1}\Omega_EP\beta^{-1}
=
\int_{\mathbb R^9}^{\oplus}
\omega((|\xi|^2/2-E)/\delta)^2
\beta^{-1}P(h-(z-|\xi|^2/2))^{-1}P\beta^{-1}\,d\xi.
\tag{5}
$$

Every nonzero fiber has $|\operatorname{Re}(z-|\xi|^2/2)|\le2\delta<\delta_0$. Thus (3) proves

$$
\boxed{
\sup_{E\ge0,\ |\operatorname{Re}z-E|\le\delta,\ 0<|\operatorname{Im}z|\le1}
\|\beta^{-1}P\Omega_E(K-z)^{-1}\Omega_EP\beta^{-1}\|
\le C_0 .
}
\tag{6}
$$

This is an exact resummation of the complete inner Hamiltonian before any outer scale is introduced. It is uniform in $E$, even though the source estimate used to apply it to a parent eigenvector may depend on an upper energy ceiling.

Let $\mathcal E_{E,\epsilon}=\mathbf1_{[E-\epsilon,E+\epsilon]}(K)$, with $0<\epsilon\le\min\{\delta,1\}$. Spectral positivity gives

$$
\mathcal E_{E,\epsilon}
\le 2\epsilon\,\operatorname{Im}(K-E-i\epsilon)^{-1}.
\tag{7}
$$

Sandwiching (7) by $P\Omega_E\beta^{-1}$ and its adjoint, and using (6), yields

$$
\|\beta^{-1}P\Omega_E\mathcal E_{E,\epsilon}\|
\le (2C_0\epsilon)^{1/2}.
\tag{8}
$$

Consequently, for every $L\ge1$,

$$
\boxed{
\|\mathbf1_{\{\beta\le L\}}P\Omega_E\mathcal E_{E,\epsilon}\|
\le (2C_0)^{1/2}L\sqrt\epsilon .
}
\tag{9}
$$

The operator norm in (9) is on the complete product space. In particular it permits a vector with arbitrary child spectral correlations and arbitrary outer angular modes. Multiplication by an outer annulus cutoff on the left preserves the bound.

For $\epsilon=cR^{-2}$ and $L=\eta R$, it becomes

$$
\|\mathbf1_{\{\beta\le\eta R\}}P\Omega_E
\mathbf1_{\{|K-E|\le cR^{-2}\}}\|
\le (2C_0c)^{1/2}\eta .
\tag{10}
$$

Thus a spectrally narrow packet belonging to the zero-child branch cannot put most of its norm in a sufficiently narrow deep cone. There is no factor $(R/L)^5$. The elementary child-only consequence of (2),

$$
\|\mathbf1_{\{\beta\le L\}}P\mathbf1_{[0,\epsilon]}(h)\|
\le C L\sqrt\epsilon,
\tag{11}
$$

is weaker than (9): equation (9) also treats a total-energy shell at positive $E$, with the outer kinetic energy close to $E$. It follows from the actual child LAP, not from replacing $h$ by an inner free operator.

The projection $P$ is essential. An actual child ground state tensored with an outer energy-shell packet would otherwise violate smallness as $L$ becomes large.

## Complete interaction on a deep cone

Fix the actual zero-deformation $3+1$ normal embedding $J$, on a padded child cone $\beta<\varepsilon_0r$, where $r=(1+|y|^2)^{1/2}$. Take smooth scalar cutoffs

$$
\chi_{\eta,R_0}(B,y)
=
a(r/R_0)b(\beta/(\eta r)),
\qquad
0<\eta<\varepsilon_0/4,\quad R_0\ge1,
\tag{12}
$$

where $a=0$ below $1$, $a=1$ above $2$, and $b=1$ below $1$, $b=0$ above $2$. All cutoff derivatives are bounded in their displayed dimensionless arguments. The actual physical form is evaluated on $J\chi_{\eta,R_0}u$, whose support remains inside the original normal chart.

The [complete vacuum geometry](fixed-rank-vacuum-geometry.md), equations (12)--(14), and [frozen curvature contraction](normal-vacuum-curvature-contraction.md) give, with $\kappa_3$ the child commutator norm,

$$
\left|q_4[Jf]-k[f]\right|
\le C\int\left\{
r^{-3}\bigl(|\nabla_{B,y}f|^2+\kappa_3^2|f|^2\bigr)
+r^{-2}|f|^2\right\}\,dB\,dy .
\tag{13}
$$

The mixed curvature-gradient term has been absorbed by Cauchy--Schwarz. The constant is uniform for all $\eta$ in (12), since one fixed padded chart at width $\varepsilon_0$ is used. Equation (13) includes the actual orbit metric, half-density, fast vacuum, and quartic contributions.

For any $u=Pu$ in the complete product form domain, the support of $\chi=\chi_{\eta,R_0}$ and (2) give

$$
\|r^{-1}\chi u\|^2
\le 4\eta^2\|\beta^{-1}u\|^2
\le C\eta^2 q_h[u].
\tag{14}
$$

No claim that $Pu$ has preserved spatial support is used. Here $u$ is ground-orthogonal before the multiplication by $\chi$.

The complete child identity has fermion potential bounded below by $-C\beta$. Since $r$ is independent of $B$,

$$
\int r^{-3}\bigl(|\nabla_B(\chi u)|^2+\kappa_3^2|\chi u|^2\bigr)
\le C\|r^{-3/2}Q_3(\chi u)\|^2
+C\int r^{-3}\beta|\chi u|^2 .
\tag{15}
$$

In the first term, the derivative of $b$ costs at most $C/(\eta r)$ and is supported where $\beta\asymp\eta r$. Therefore

$$
\begin{aligned}
\|r^{-3/2}Q_3(\chi u)\|^2
&\le CR_0^{-3}q_h[u]
+C\eta^{-2}R_0^{-3}
\|r^{-1}\mathbf1_{\{\beta\le2\eta r\}}u\|^2
\le CR_0^{-3}q_h[u],\\
\int r^{-3}\beta|\chi u|^2
&\le 2\eta\|r^{-1}\chi u\|^2
\le C\eta^3q_h[u].
\end{aligned}
\tag{16}
$$

The apparent $\eta^{-2}$ derivative loss is cancelled by the actual Hardy estimate on the same cone. The outer derivatives of both cutoffs in (12) are $O(r^{-1})$. They give

$$
\int r^{-3}|\nabla_y(\chi u)|^2
\le CR_0^{-3}t_y[u]
+CR_0^{-3}\eta^2q_h[u].
\tag{17}
$$

Combining (13)--(17) proves the actual deep-cone comparison

$$
\boxed{
\left|q_4[J\chi_{\eta,R_0}u]-k[\chi_{\eta,R_0}u]\right|
\le C(\eta^2+R_0^{-3})\,k[u],
\qquad u=Pu .
}
\tag{18}
$$

The right side contains the full exact $H_3+T_y$ form. There is no expansion of the child on an inner annulus $L$, and (18) is uniform through every $1\ll L\ll R$. First choose the cone width small and then choose $R_0$ large to make this relative error arbitrarily small.

Equation (18) compares the cutoff forms to the full input form; it does not assert the generally stronger bound by $k[\chi u]$. The spatial cutoff need not preserve the ground complement. The exact localization terms of $k[\chi u]$ remain when (18) is inserted into a parent equation.

The calculation is first made with a compact physical product core and bounded cutoffs. Equations (14)--(17), the established domain preservation of $J$, and density extend it to the product form domain. Spectral projections in (8)--(11) act on the unrestricted tensor realization.

## Source pair

For the actual outer coefficient $f_I=J^*\tau\zeta_I$, the [bulk source identity](fixed-rank-bulk-threshold-source.md) is

$$
S_\alpha f_I-J^*\tau Q_\alpha\zeta_I
=\mathcal B_{\alpha,I}+N_{\alpha,I},
\qquad
N_{\alpha,I}=J^*[Q_\alpha,\tau]\zeta_I .
\tag{19}
$$

Since $P$ commutes with the exact product supercharge $S_\alpha$, the ground-reduced equation has the two separate terms $P\mathcal B_{\alpha,I}$ and $PN_{\alpha,I}$. The equation for $Q_\alpha\zeta_I$ has its corresponding two terms as well. Neither (6) nor (18) deletes any of them. Spectral filtering, followed by spatial localization, must use this exact order and retain its commutators.

Equation (18) pays the complete exterior inverse-square interaction on the zero-child continuum; equation (10) gives a scale-matched uncertainty estimate for its exact total-energy packets. They do not bound the full unfiltered conic source of a parent eigenvector, and do not by themselves prove an SU(4) first moment.

At a positive inherited child threshold $\lambda$, one cannot replace $h$ in (2) by $|h-\lambda|$. Even at an ordinary open continuum energy, the corresponding inverse absolute-energy spectral integral can have a logarithmic divergence. A positive-threshold version of (9) instead requires an actual critical truncated-resolvent estimate, with the true $\lambda$-eigenprojection removed, on the child branch under consideration. The concurrent [positive-threshold endpoint localization](positive-threshold-endpoint-localization.md) supplies that input on a fixed finite sum of high ordinary SU(3) sectors; it does not cover the complete unrestricted child in (1). The current result closes a specific unrestricted zero-child part of the deep-scale problem while keeping that distinction explicit.

The complementary [hybrid threshold row](su4-hybrid-threshold-row.md) removes the radial coarse-to-fine source loss by retaining the exact child in the deep region and using a corrected inner lift only outside it. The [exact child outer current](exact-child-outer-current.md) proves the full product first moment once the complete charge source has the required weight. Their remaining lateral matching and principal-current positivity requirements are separate from the zero-child estimates proved here.

