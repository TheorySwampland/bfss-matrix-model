# Block frame connection

Twelfth-batch continuation: [Global physical frame reduction](global-frame-reduction.md) constructs a closed self-adjoint pencil in the exact analysis-range metric, with the core retained. It does not assert symmetry of the local operator below or identify the global pencil with a canonical slow direct sum. [Smooth common fast band](common-fast-band.md) supplies one local extraction for all sixteen charge directions, retaining its normal-column algebra defect.

## Result

The angular localization source in the [projected block equation](block-channel-equation.md) is an exact operator on the family of retained coefficients, up to a defect controlled by the first radius moment of physical reconstruction. This removes the need to estimate that source directly by a first radius moment of the retained state. The resulting operator mixes charts and integrates fast variables. Its symmetry, and compatibility with the chart-dependent choice of supercharge, remain separate conditions.

Use the complete degree-zero root partition $\{\chi_\alpha\}$ of [Ordered root partition](root-partition.md), with

$$
\sum_\alpha\chi_\alpha^2=1,
\qquad
\sum_\alpha|\nabla\chi_\alpha|^2\le CN^4r^{-2}.
\tag{1}
$$

Here $\chi_\alpha$ denotes the scalar root multiplier; the fast vacuum enters through the isometry $J_\alpha$. Set $\zeta_\alpha=\zeta(t_\alpha)$, where $\zeta=1$ on $[0,1]$ and vanishes on $[2,\infty)$. Keep the radial cutoff separate:

$$
\boldsymbol\Psi_R=\zeta_R\boldsymbol\Psi,
\qquad
T_\alpha=J_\alpha^*U_\alpha\zeta_\alpha\chi_\alpha,
\qquad
\eta=T\boldsymbol\Psi_R.
\tag{2}
$$

The matrix $\boldsymbol\Psi$ is the finite unnormalized physical Clifford multiplet in [Projected block equation](block-channel-equation.md#chart-dependent-charge). It contains the original state as a column and satisfies $Q_v\boldsymbol\Psi=\sqrt\varepsilon\,\boldsymbol\Psi\gamma(v)$. All norms may be read as Hilbert--Schmidt norms. Define

$$
A=T^*T\le I,
\qquad
G=TT^*,
\qquad
\delta=\boldsymbol\Psi_R-T^*\eta=(I-A)\boldsymbol\Psi_R.
\tag{3}
$$

The contraction assertion follows from $\|J_\alpha^*\|=1$, the exact slice unitaries, and $\sum_\alpha\zeta_\alpha^2\chi_\alpha^2\le1$. The reconstruction result in [Block reconstruction](block-reconstruction.md) supplies

$$
\mathcal D_1:=\|\sqrt r\,\delta\|
\le \sqrt{\mathcal T_1}+c_1(R)^{1/2}\sqrt{\mathcal W_1},
\qquad
c_p(R)=\left(1+\frac{16}{R^2}\right)^{p/2}.
\tag{4}
$$

Here $\mathcal T_1$ is the first-radius moment of the removed off-block tail, and $\mathcal W_1=\sum_\alpha\|\sqrt B\,w_\alpha\|^2$ is the captured complement moment. At $\varepsilon=O(N^{-1})$ and $R\gg N^{23/2}$, that result gives $\mathcal D_1\le CN^{9/4}\sqrt{\nu(R)}$, where $\nu(R)=\int_{r\ge R}\|\boldsymbol\Psi\|_{\rm HS}^2$. No first radius moment of $\eta$ is asserted.

## Angular operator

For the fixed selected spinor $v_\alpha$ on each branch, define the row

$$
L_\alpha=J_\alpha^*U_\alpha\zeta_\alpha[Q_{v_\alpha},\chi_\alpha],
\qquad
K=LT^*.
\tag{5}
$$

The angular source is $\kappa^{\rm ang}=L\boldsymbol\Psi_R$. Hence the exact reconstruction identity is

$$
\boxed{\quad
\kappa^{\rm ang}=K\eta+\ell,
\qquad
\ell=L\delta.
\quad}
\tag{6}
$$

In particular the matrix entry of the operator is

$$
K_{\alpha\beta}
=J_\alpha^*U_\alpha\zeta_\alpha
[Q_{v_\alpha},\chi_\alpha]
\chi_\beta\zeta_\beta U_\beta^*J_\beta.
\tag{7}
$$

There is no additional factor $\chi_\alpha$ in this row. The output row already contains the derivative of $\chi_\alpha$, while the synthesis column contains $\chi_\beta$. Formula (7) includes the change from the $\beta$ slice to the $\alpha$ slice and both fast-line operations. It is generally an integral operator between different slow coordinate spaces, rather than multiplication by a slow one-form.

Multiplication by $B$ commutes with $J_\alpha^*$, and $B\le r$ on every slice. The exact Clifford symbol identity and (1) imply, for $s\ge0$ whenever the right side is finite,

$$
\begin{aligned}
\|B^sL\Phi\|^2
&\le\frac12\sum_\alpha\int
B_\alpha^{2s}\zeta_\alpha^2
|\nabla\chi_\alpha|^2\|\Phi\|^2\\
&\le CN^4\|r^{s-1}\Phi\|^2.
\end{aligned}
\tag{8}
$$

The pointwise symbol norm is independent of the selected unit spinor. Thus the sum is bounded directly by the quadratic derivative budget, without a factor counting branches. In particular,

$$
\boxed{
\|B^{3/2}\ell\|\le CN^2\mathcal D_1
\le CN^{17/4}\sqrt{\nu(R)},
\qquad
\|BK\eta\|\le CN^2\|\eta\|.
}
\tag{9}
$$

The second estimate holds on the natural domain of $K$ and extends $BK$ boundedly. For coefficient inputs supported in $B\ge R/2$, synthesis is supported in $r\ge R/2$, so also $\|K\eta\|\le CN^2R^{-1}\|\eta\|$. The operator may move slow support between branches; this estimate does not assert invariance of a sharp slow radial cutoff.

The synthesis weight estimate from the reconstruction lemma is

$$
\|r^{p/2}T^*\eta\|^2
\le c_p(R)\|B^{p/2}\eta\|^2
\quad (p\ge0)
\tag{10}
$$

for such exterior coefficient inputs. Its use with $p=1$ in (8) gives the relative weighted operator bound

$$
\|B^{3/2}K\eta\|
\le CN^2c_1(R)^{1/2}\|\sqrt B\,\eta\|.
\tag{11}
$$

Equation (11) describes the order of $K$; it does not supply a moment for the actual retained vector. Equation (9), which uses the moment of $\delta$, is the estimate needed for the residual in (6).

## Projected equation

Let $D_{\rm loc}=\bigoplus_\alpha(D_\alpha+W_\alpha)$ retain the exact Berry and compressed remainder diagonal from the projected block equation. Put $(\Gamma\eta)_\alpha=\eta_\alpha\gamma(v_\alpha)$. Then the exact equation becomes

$$
\boxed{
(D_{\rm loc}-K)\eta
=\sqrt\varepsilon\,\Gamma\eta
+\ell+\kappa^t+e+\kappa^{\rm rad}.
}
\tag{12}
$$

The off-block and radial sources remain

$$
\begin{aligned}
\kappa^t_\alpha
&=J_\alpha^*U_\alpha[Q_{v_\alpha},\zeta_\alpha]
\chi_\alpha\boldsymbol\Psi_R,\\
\kappa^{\rm rad}_\alpha
&=J_\alpha^*U_\alpha\zeta_\alpha\chi_\alpha
[Q_{v_\alpha},\zeta_R]\boldsymbol\Psi.
\end{aligned}
\tag{13}
$$

The intrinsic complement source $e$ is unchanged. The earlier estimates and (9) give

$$
\|B^{3/2}(\ell+\kappa^t+e)\|
\le C\left(N^{17/4}+N^{45/4}+N^{39/4}\right)
\sqrt{\nu(R)}.
\tag{14}
$$

The genuine radial source is supported in the image of $R\le r\le2R$ and satisfies

$$
\|B^{3/2}\kappa^{\rm rad}\|
\le C\sqrt R\,
\|\mathbf1_{\{R\le r\le2R\}}\boldsymbol\Psi\|.
\tag{15}
$$

It is finite for each fixed $R$. No decay of this expression with $R$, and no comparison to a nonzero retained norm, follows from square integrability alone. The angular source has been absorbed into $K$; the radial source in (13) has not been removed.

## Covariance and dilation

Under a change of vacuum phase $J_\alpha\mapsto J_\alpha e^{i\theta_\alpha(b)}$, let $H=\bigoplus_\alpha e^{-i\theta_\alpha}$. Then

$$
T\mapsto HT,
\qquad L\mapsto HL,
\qquad K\mapsto HKH^*,
\qquad G\mapsto HGH^*.
\tag{16}
$$

The local compressed charge transforms by the same conjugation, with the Berry term supplying its derivative contribution. Thus (12) is phase covariant. The analogous statement holds for unitary changes of the coefficient frame.

The root multipliers are homogeneous of degree zero. For the physical Euler dilation generator $\mathcal B=-i(X\cdot\nabla+d/2)$ this gives $[\mathcal B,\chi_\alpha]=0$ exactly. Angular localization therefore contributes no scalar Euler commutator. The fast cutoff, slice transformation, and moving vacuum still contribute to commutators with $T$; degree-zero scalar homogeneity does not eliminate these terms.

## Metric condition

The coefficient family is overcomplete, and $A\le I$ need not be the identity. Let $S=\overline{\operatorname{ran}T}$, and restrict $G$ to $S$. On $E=\operatorname{ran}T=\operatorname{Dom}(G^{-1/2})$, the metric transported from the minimal physical preimage is the closed form

$$
q_G(u,v)=\langle G^{-1/2}u,G^{-1/2}v\rangle.
\tag{17}
$$

It corresponds to the physical space $(\ker T)^\perp$. It is a form metric: the notation $\langle u,G^+v\rangle$ additionally requires $v\in\operatorname{Dom}(G^+)$. Capture of one actual vector does not give a uniform lower frame bound or remove $\ker T$.

Write $M=D_{\rm loc}-LT^*$. For $M$ to be symmetric in (17), it must first preserve the relevant domain in $E$. On a common test domain where the compositions exist, a necessary formal condition is

$$
\boxed{
MG=GM^*,
\qquad
[D_{\rm loc},G]=LAT^*-TAL^*.
}
\tag{18}
$$

More precisely, for tests $f,g$ such that $Gf,Gg,MGf,MGg\in E$, symmetry on those vectors is equivalent to $\langle MGf,g\rangle=\langle f,MGg\rangle$. Extending it to a symmetric or self-adjoint realization requires the corresponding metric graph-domain argument. Formula (18) uses the formal symmetry of the local diagonal; it is not implied by (8).

Even an idealized exact branch intertwining displays a possible defect. If, on a common core, one had

$$
D_\alpha T_\alpha=T_\alpha Q_{v_\alpha}+L_\alpha,
\qquad
C_{\alpha\beta}
=T_\alpha(Q_{v_\alpha}-Q_{v_\beta})T_\beta^*,
\tag{19}
$$

then direct multiplication would give

$$
MG-GM^*
=C+L(I-A)T^*-T(I-A)L^*.
\tag{20}
$$

For a common charge the first term vanishes; nonisometry still leaves the two complement terms. Different selected charges add the cross-chart term $C$, even for an isometric analysis map. In the actual block equation (19) also has the known fast-cutoff and intrinsic feedback terms, so (20) is an explanatory algebraic model, not an identity discarding those terms.

There is an additional concrete issue with squaring (12). Although $\Gamma$ commutes with the rowwise local diagonal, it need not commute with $K$:

$$
((K\Gamma-\Gamma K)\eta)_\alpha
=\sum_\beta K_{\alpha\beta}\eta_\beta
\bigl(\gamma(v_\beta)-\gamma(v_\alpha)\bigr).
\tag{21}
$$

The partner equation therefore has local operator $D_{\rm loc}-\Gamma K\Gamma$. It is not automatically a second equation for the same self-adjoint charge. Even if (18) were established, $\Gamma$ would also have to be compatible with the metric; its formal metric symmetry condition is $\Gamma G=G\Gamma$. These requirements explain precisely why (6) and (12) close the angular source as an operator identity but do not yet construct an assembled self-adjoint slow Hamiltonian or an internal spectral atom.
