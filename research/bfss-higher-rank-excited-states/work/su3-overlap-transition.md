# SU(3) overlap transition

Date: 2026-10-12. Status: a local coordinate, half-density, and Clifford comparison on the regular overlap of the $2+1$ and $1+1+1$ channel. The comparison gives an actual physical embedding estimate in the slow first-order graph norm, including one derivative of the transition coefficients. It has not been independently reviewed. The companion [regular chart graph comparison](regular-chart-graph-comparison.md) proves the corresponding extraction estimate on actual physical form-domain inputs and the local cancellation of partition sources. Neither note assembles a global product-channel operator.

## Result

Fix a compact normalized regular commuting region inside a sufficiently small $2+1$ cone. At physical radius $R$, the outer separation is comparable to $R$, the inner separation is comparable to $\delta R$, and all three root separations are bounded below by $c_\delta R$. Here $\delta>0$ is fixed. Constants below may diverge when $\delta$ tends to zero.

Let $J_{111}$ be the scalar three-root embedding in the regular normal slice, and let $J_{(12)3}=J_3J_2$ be the physical nested embedding: $J_2$ uses the scalar internal SU(2) line and $J_3$ uses the covariant full-internal-block cross-block line. Both embeddings include the exact positive physical density and smooth compact fast cutoffs. Their eighteen slow coordinates use the same trace-metric Jacobi identification, and their slow Clifford factors use the same labeled Cartan frame. Let $U$ be the exact unitary coordinate and Clifford transition from the regular representation into the nested representation.

On a smaller annular overlap, put $D_R=UJ_{111}-J_{(12)3}$. For a smooth slow coefficient $f$ supported in the smaller overlap,

$$
\boxed{
\|D_Rf\|
\le C_\delta\left(R^{-3/2}\|f\|+R^{-2}\|\nabla_af\|\right).
}
\tag{1}
$$

Use the compatible local trivializations of the fast and Cartan Clifford bundles described below. For each slow coordinate derivative, the derivative of the transition operator satisfies

$$
\boxed{
\|\nabla_a(D_Rf)-D_R(\nabla_af)\|
\le C_\delta\left(R^{-5/2}\|f\|+R^{-3}\|\nabla_af\|\right).
}
\tag{2}
$$

Equation (2) is a commutator estimate. The full derivative $\nabla_a(D_Rf)$ also contains $D_R\nabla_af$; it is not automatically smaller by another power of $R$ on a general oscillatory coefficient. Both estimates extend to the indicated first-order graph domain by closure.

The linear normal-coordinate transformation has a fixed, generally nonzero shear on this overlap. Including it exactly makes the leading vacuum agree. The remaining orders in (1) have different origins: nonlinear fast coordinates, gauge action, density, and the full-internal-block dependence cost $R^{-3/2}$; the nonlinear change of the slow coordinate costs $R^{-2}\nabla_a$. Consequently (1) is not an unrestricted $L^2$-operator-norm assertion.

## Source and convention

The [unit entry](../ENTRY.md) is the scope of this calculation. The exact physical fast-slice formulas and scalar root line are those of the authorized [fast-analysis source](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), specifically its slice lemma and fast-line lemma, at the version fixed in [input/README.md](../input/README.md). The [intrinsic $2+1$ slice](positive-energy-projection.md#intrinsic-su3-slice) includes its fast-dependent positive density. The [covariant fast-line note](covariant-fast-moment.md) supplies the full-internal-block section, its finite parameter derivatives, and every prescribed finite oscillator moment. The phase and exact product identification on a commuting internal tuple are proved in [covariant channel diagonal form](covariant-channel-diagonal-form.md#phase-and-berry-form-on-the-commuting-locus).

Work in a labeled regular Weyl patch. Write its three diagonal spatial vectors as $c^1,c^2,c^3\in\mathbb R^9$, with $c^1+c^2+c^3=0$, and put

$$
u=c^1-c^2,\qquad
c=\frac{c^1+c^2}{2}-c^3,\qquad
e=\frac c{|c|},\qquad
\lambda_+=c+\frac u2,\qquad
\lambda_-=c-\frac u2.
\tag{3}
$$

The eighteen mass-normalized slow variables $a$ are a fixed linear rescaling of $(u,c)$ using the trace metric. Constants in (1) are unaffected by this rescaling. A complex root plane is regarded as a real two-dimensional color plane. Its transverse spatial fast fiber therefore has sixteen real dimensions.

At the commuting tuple, the nested fast variables are

$$
\eta=(Z_{12},Y_{13},Y_{23}),\qquad
Z_{12}\in u^\perp\otimes\mathbb R^2,\qquad
Y_{13},Y_{23}\in e^\perp\otimes\mathbb R^2.
\tag{4}
$$

All statements are local in smooth orthonormal spatial frames. Such frames and their finite derivatives are uniform on a finite cover of the fixed compact normalized region; derivatives in physical $a$ cost $R^{-1}$. The corresponding finite Clifford identifications are included in these trivializations.

## Exact linear identification

For $\alpha=13,23$, let $\lambda_\alpha=\lambda_+,\lambda_-$, respectively, put $n_\alpha=\lambda_\alpha/|\lambda_\alpha|$, and define

$$
T_\alpha
=\left.\Pi_{n_\alpha^\perp}\right|_{e^\perp}
\otimes I_{\mathbb R^2}.
\tag{5}
$$

The regular root-normal coordinate is, to first order,

$$
q_{12}=Z_{12},\qquad q_\alpha=T_\alpha Y_\alpha.
\tag{6}
$$

Indeed, an infinitesimal gauge rotation changes a root vector by a multiple of $\lambda_\alpha$. Removing its $n_\alpha$ component leaves precisely (5). The associated gauge angle is $O(|Y_\alpha|/R)$, even though the quotient-coordinate map $T_\alpha$ need not approach the identity as $R$ increases.

For a real spatial hyperplane the absolute determinant of orthogonal projection from $e^\perp$ to $n^\perp$ is $|e\cdot n|$. The second color component gives a second identical factor, so

$$
|\det T_\alpha|=|e\cdot n_\alpha|^2.
\tag{7}
$$

This remains uniformly bounded away from zero on the chosen small cone. With matching fixed orbit-volume and trace-coordinate normalizations, the leading quotient densities are

$$
\begin{aligned}
j_{(12)3,0}
&=|u|^2\prod_{\alpha=13,23}|\lambda_\alpha\cdot e|^2,\\
j_{111,0}
&=|u|^2\prod_{\alpha=13,23}|\lambda_\alpha|^2.
\end{aligned}
\tag{8}
$$

The inner factor is the SU(2) orbit density; the two other factors are the rootwise off-block orbit densities. Equations (7) and (8) give the exact identity

$$
\boxed{
j_{(12)3,0}=j_{111,0}\prod_{\alpha=13,23}|\det T_\alpha|.
}
\tag{9}
$$

Thus the leading half-density is exactly the half-density of the rootwise shear, not an error to estimate by $O(\delta)$.

For clarity, normalize the one-root bosonic ground state with frequency $\omega_\alpha$, where $\omega_\alpha$ is the fixed-convention constant times $|\lambda_\alpha|$. In the regular perpendicular fiber it is

$$
\chi_\alpha^\perp(q)
=\left(\frac{\omega_\alpha}{\pi}\right)^4
\exp\!\left(-\frac{\omega_\alpha|q|^2}{2}\right)
\Omega(n_\alpha).
\tag{10}
$$

The exact commuting $e$-slice expression is therefore

$$
\chi_\alpha^e(Y)
=|e\cdot n_\alpha|
\left(\frac{\omega_\alpha}{\pi}\right)^4
\exp\!\left(-\frac{\omega_\alpha|T_\alpha Y|^2}{2}\right)
\Omega(n_\alpha).
\tag{11}
$$

Its normalization follows by changing variables $q=T_\alpha Y$. The positive linear half-density unitary maps (10) exactly to (11). The cross-block covariant section at a commuting internal tuple is the product of these two sections, in the positive-overlap phase fixed by the scalar reference. Multiplying by the internal $12$ section gives the same three-root product as $J_{111}$. Each root section is even, so the fixed association of root Clifford factors introduces no sign.

The fermionic gauge transformation away from $\eta=0$ is not included in this exact leading equality; it is one of the small nonlinear terms below. Replacing the full-internal-block covariant section by the scalar-center section with both cross-block frequencies evaluated at $c$ would already change (11) at a commuting internal tuple. For fixed $|u|/|c|\asymp\delta$, that error does not decay with $R$.

## Nonlinear physical transition

The off-diagonal infinitesimal gauge map at a regular commuting tuple has singular values bounded below by $c_\delta R$. Fix its inverse on the off-diagonal gauge algebra, using the same residual torus convention in both charts. The implicit-function theorem on the compact normalized region gives a unique smooth gauge adjustment and slice transition on a smaller tube. Homogeneity then supplies uniform finite derivative bounds.

Write this transition from the nested slice to the regular slice as

$$
\Phi(a,\eta)=(a',q),\qquad g(a,\eta)\in SU(3).
$$

At $\eta=0$, $a'=a$, $q=0$, and $g=1$. Its normal differential is (6). Both fast slices have zero Cartan tangent component, and the linear gauge adjustment sends the commuting tuple into off-diagonal colors. Hence the slow differential in a fast direction vanishes. Taylor's formula on the normalized tube consequently gives

$$
\begin{aligned}
a'-a&=O_\delta(|\eta|^2/R),\\
q-T_a\eta&=O_\delta(|\eta|^2/R),\\
\log g(a,\eta)&=O_\delta(|\eta|/R),
\end{aligned}
\tag{12}
$$

where $T_a=I_{12}\oplus T_{13}\oplus T_{23}$. Here and below the bounds include the fixed finite derivatives used in the argument. One physical slow derivative of a coefficient in (12) costs another factor $R^{-1}$.

The exact unitary transition between the two flat physical representations has the form

$$
(Uv)(a,\eta)
=|\det D\Phi(a,\eta)|^{1/2}
\mathcal U_F(g(a,\eta))\,v(a',q).
\tag{13}
$$

The local residual-torus convention is the same on both sides, so (13) includes the actual gauge action on the full finite Clifford module. It follows from the equality of the physical orbit measures and is not obtained by retaining only the zero-fast-displacement density. Smoothness, (12), and invertibility of $T_a$ give

$$
\begin{aligned}
|\det D\Phi(a,\eta)|^{1/2}
&=|\det T_a|^{1/2}
\left(1+O_\delta(|\eta|/R)\right),\\
\mathcal U_F(g(a,\eta))
&=I+O_\delta(|\eta|/R).
\end{aligned}
\tag{14}
$$

A possible higher-order vanishing of the linear density correction is unnecessary. Its stated order already suffices.

On one annulus use a fixed scale $R$ and set $a=R\bar a$, $\eta=R^{-1/2}t$. After the exact linear identification, (12) becomes

$$
\begin{aligned}
a'-a&=R^{-2}A_R(\bar a,t),\\
\sqrt R\,q-T_{\bar a}t&=R^{-3/2}Q_R(\bar a,t),\\
\mathcal U_F(g)-I&=R^{-3/2}G_R(\bar a,t).
\end{aligned}
\tag{15}
$$

The first two coefficients have at most quadratic growth in $t$, and the third has at most linear growth, with corresponding bounds for the required finite derivatives. The remainder half-density in (14) has the same $R^{-3/2}$ scale and polynomial bounds. These assertions are uniform on a sufficiently small fixed tube $R^{-3/2}|t|<\varepsilon_\delta$. A slow derivative at fixed $t$ is $R^{-1}\partial_{\bar a}$.

## Dependence on the internal fast variable

The nested cross-block line is evaluated at the actual internal tuple, not only its commuting part. Write that tuple as $B_0(a)+Z_{12}$ in the internal SU(2) slice. The finite parameter estimates for the covariant section give, in every prescribed finite oscillator norm,

$$
\left\|
\chi_{\mathrm{cov}}\!\left(\frac{B_0+Z_{12}}R\right)
-\chi_{\mathrm{cov}}\!\left(\frac{B_0}R\right)
\right\|_{\mathcal W_f^m}
\le C_{m,\delta}\frac{|Z_{12}|}{R}.
\tag{16}
$$

Smooth local frame transport is understood in (16). At $Z_{12}=0$, the second section is exactly the product identified in (11). The normalized inner SU(2) vacuum has

$$
\||Z_{12}|^k\chi_{12}\|_f
\le C_{k,\delta}R^{-k/2}.
\tag{17}
$$

Multiplying (16) by this known inner vacuum and integrating therefore costs $C_\delta R^{-3/2}$. Differentiating its coefficients once in $a$ costs $C_\delta R^{-5/2}$. This step uses parameter derivatives of the covariant line, not an exact common cross-block kernel at a noncommuting internal tuple.

## Graph estimate

Choose fast cutoffs equal to one on a smaller common tube and supported strictly inside a larger common tube. Choose the slow support inside a slightly larger regular annulus so that the coordinate interpolation remains in the charts. All required cutoff-tail estimates use only finitely many moments of the known root sections. They can be made $O(R^{-N})$ for any prescribed finite $N$, including the needed finite derivatives, and absorbed below.

In the scaled fast variable, the normalized root section and its required oscillator and slow-parameter derivatives have uniform moments. Weighted Sobolev estimates in the finite fast dimension also give the pointwise bounds needed for the following changes of variables. Applying the fundamental theorem of calculus to the scaled fast displacement in (15), and then using these moments, bounds the fast-coordinate contribution to $D_Rf$ by $C_\delta R^{-3/2}\|f\|$. Equations (14), (16), and (17) give the same bound for the density, Clifford, and internal-parameter contributions. Changing the commuting parameter inside a root section costs $O(R^{-3})\|f\|$, which is smaller.

The slow coefficient changes by

$$
f(a')-f(a)
=\int_0^1(a'-a)\cdot\nabla_af\bigl(a+s(a'-a)\bigr)\,ds.
\tag{18}
$$

The interpolated coordinate changes have uniformly bounded Jacobians on the chosen tube. The first line of (15), the quadratic moment of the known section, and Cauchy--Schwarz give

$$
\|\chi_R(a,t)[f(a')-f(a)]\|_{L^2_{a,t}}
\le C_\delta R^{-2}\|\nabla_af\|.
\tag{19}
$$

These estimates prove (1). In particular the proof estimates the full coordinate pullback of a physical test embedding, rather than comparing only frozen Gaussian profiles at the same displayed coordinates.

To prove (2), differentiate this construction in a compatible slow trivialization and subtract the same construction applied to $\nabla_af$. Every remaining derivative hits a transition coefficient, a fast section, a frame connection, or a cutoff. The normalized slow dependence costs $R^{-1}$ in each case. Differentiation of $f(a')$ also gives $(\partial_a a'-I)\nabla_af(a')$, whose coefficient is $O_\delta(R^{-3}\langle t\rangle^2)$. The same moment and interpolation argument gives exactly the two terms on the right side of (2). This argument avoids differentiating $f$ twice: the putative second derivatives cancel in the commutator representation before the norm estimate.

The density pullback, smooth fast cutoff, and gauge reconstruction map compactly supported smooth slow coefficients into the physical form domain. Estimate (1) then extends the difference map from its slow first-order core, and the same core argument extends the commutator in (2). No oscillator moment of an unknown physical input is required for either estimate.

## Extraction and complement boundary

Taking the adjoint of (1) directly gives a dual slow-graph estimate for the difference of extractions. It does not, by itself, give its $L^2$ output norm on an arbitrary physical $L^2$ vector, because the slow translation in (18) must still be controlled. The companion [actual graph comparison](regular-chart-graph-comparison.md#bra-estimate) treats the extraction bra directly against the actual input and uses the physical annular inequality

$$
\|\nabla_Xv\|^2\le 2q_3[v]+C_\delta R\|v\|^2
\tag{20}
$$

to obtain

$$
\|(L_{(12)3}-L_{111})v\|
\le C_\delta R^{-3/2}\|v\|
+C_\delta R^{-2}q_3[v]^{1/2}.
\tag{21}
$$

That note also proves that the first-order partition sources, after transport into the same fully scalar output, have remainder

$$
C_\delta R^{-5/2}\|v\|
+C_\delta R^{-3}q_3[v]^{1/2}.
\tag{22}
$$

The cancellation is defined only after the second, internal extraction. The singly extracted $2+1$ coefficient belongs to the full internal SU(2) space, so a global assembled channel domain and its complementary reconstruction remain separate questions.

There is also a sharp distinction between (21) and a complement estimate. Bounded physical form energy alone cannot imply that the discarded fast component is $O(R^{-3/2})$. In a regular chart, take a normalized retained trial $p_R$ of bounded energy and an orthogonal neutral fast excited trial $g_R$ of energy $O(R)$, with the same regular annular support and the usual compact fast cutoff. Such a $g_R$ is obtained from a fixed neutral oscillator excitation, normalized after projection off the scalar line. Then

$$
v_R=\sqrt{1-R^{-1}}\,p_R+R^{-1/2}g_R
\tag{23}
$$

has uniformly bounded form energy by the charge triangle inequality, whereas its complementary norm is $R^{-1/2}$. This construction is a physical gauge-equivariant form-domain construction, not an arbitrary nongauge oscillator vector. It excludes an $R^{-3/2}$ complementary norm bound based on a form-energy ceiling alone. An improved complement estimate for eigenvectors or spectrally restricted states must use their equation and the off-diagonal coupling. The present transition calculation does not supply that additional argument.

The concrete local conclusion is therefore the exact leading coordinate, density, and Clifford matching, the graph estimates (1)--(2), and, with the companion argument, the actual extraction and local source estimates (21)--(22). The remaining global comparison must retain the internal complement and establish a closed channel operator on which its proposed resolvent or division estimate is valid.
