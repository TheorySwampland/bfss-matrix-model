# Quantitative fast orbit chart

This note addresses the injectivity part of the [physical slice task](live-graph-slice-task18.md), with the [entry](../ENTRY.md) and [problem](../input/problem.md) retained as the objective. It proves a genuine coordinate chart with explicit metric and measure bounds. Its constants are independent of rank and of the largest diagonal gap. The domain includes the entire frozen fast Gram cap, rather than a fast Hilbert–Schmidt ball of rank-independent radius.

The chart is a parametrization by a partial fast orbit and a moving normal bundle. It is not a quotient by a graph subgroup: the fast and slow color subspaces need not be Lie subalgebras. Transport of the full physical Gauss constraints, orbital fermion action, and physical heat comparison remains separate.

## Reference and coordinate

Fix a simple slow graph, its orthogonal color projections `S,F`, and a traceless commuting diagonal nine-tuple `D^0`. At every unordered fast root `e={i,j}`, set

\[
d^0_{ij}=d_i^0-d_j^0,\qquad
\omega^0_{ij}=|d^0_{ij}|\ge r>0,
\qquad
(\Omega_0K)_{ij}=\omega^0_{ij}K_{ij}.
\tag{1}
\]

Here `Ω_0` acts on the real space of fast Hermitian color matrices, with two real directions per unordered root. All color norms and spatial tuple norms are physical Hilbert–Schmidt norms. For a Hermitian tuple define

\[
\rho(Z)=\left\|\sum_I Z_I^2\right\|_{\rm op}^{1/2}.
\tag{2}
\]

This is the operator norm of the column `v↦(Z_Iv)_I`, so it is a norm, is invariant under simultaneous unitary conjugation, and satisfies `rho(Z)≤||Z||_HS`.

Let `V_0` be the real fast normal space given by `d^0_ij·Z_ij=0`. For a traceless diagonal variation `H=diag(h_i)`, with `h_i∈R⁹`, put `D=D^0+H`, `d_ij=d^0_ij+h_i−h_j`, and define the rootwise projection

\[
(P_DZ)_{ij}
=\left(I-\frac{d_{ij}d_{ij}^{\mathsf T}}{|d_{ij}|^2}\right)Z_{ij}
\quad(ij\text{ fast}).
\tag{3}
\]

The real spatial projection respects Hermitian root pairing. It sends `V_0` into the actual fast normal space `V_D`.

Use the gap-weighted fast angle

\[
q=\Omega_0K,\qquad K=\Omega_0^{-1}q,
\]
\[
\Phi(q,H,A,Z)
=e^{iK}\bigl(D^0+H+A+P_DZ\bigr)e^{-iK}.
\tag{4}
\]

The slow off-diagonal tuple `A` has zero diagonal. In particular, every diagonal coordinate belongs to `H`; no diagonal degree of freedom is frozen by this parametrization.

## Explicit domain

Let `Δ` be the maximum slow degree, take positive cap parameters `σ,τ`, and set `α=√Δ σ`. Choose

\[
0<\kappa\le\frac1{40},
\qquad
\alpha+\tau\le\kappa r.
\tag{5}
\]

The parameter domain is the convex open product

\[
\mathcal U=\left\{
\begin{array}{l}
q\in F:\ \|q\|_{\rm HS}<\kappa r,\\
H\text{ diagonal traceless}:\ \|H\|_{\rm HS}<\kappa r,\\
A\text{ slow off diagonal}:\ \sum_{I,j}|A_{I,ij}|^2<\sigma^2\ \text{for every }i,\\
Z\in V_0:\ \rho(Z)<\tau
\end{array}\right\}.
\tag{6}
\]

The row constraints on `A` are Euclidean norm balls on linear row maps. The `Z` constraint is an operator-norm ball on the linear space `V_0`. Thus neither constraint spoils convexity. No Hilbert–Schmidt bound independent of `N` is imposed on `A` or `Z`.

The sparse row cap implies `rho(A)≤α`: the scalar matrix `b_ij=|A_ij|_(C⁹)` is symmetric, its row sums are at most `√Δ σ`, and it majorizes the tuple column map. Also

\[
|d_{ij}|\ge r_D:=r-\sqrt2\,\|H\|_{\rm HS}
\ge(1-\sqrt2\kappa)r>\frac r2,
\qquad
\|K\|_{\rm op}\le\frac{\|q\|_{\rm HS}}r<\kappa.
\tag{7}
\]

Thus every fast normal projection used in (3) is well defined throughout the domain.

## Uniform projector control

For a real nonzero vector `d`, write `P_d=I−nn^T`, `n=d/|d|`. Its exact derivative is

\[
D_hP_d
=-\frac{(P_dh)n^{\mathsf T}+n(P_dh)^{\mathsf T}}{|d|},
\qquad
\|D_hP_d\|_{\rm op}=\frac{|P_dh|}{|d|}.
\tag{8}
\]

The equality uses orthogonality of `P_dh` and `n`; there is no factor two in the spatial operator norm. If `Z∈V_0` and `rho(Z)≤τ`, its row amplitudes satisfy `Σ_j|Z_ij|²≤τ²`. Consequently the physical ordered-root sum gives

\[
\begin{aligned}
\|D_DP_D[H']Z\|_{\rm HS}^2
&\le\frac1{r_D^2}\sum_{ij\text{ fast, ordered}}
|h'_i-h'_j|^2|Z_{ij}|^2\\
&\le\frac{4\tau^2}{r_D^2}\|H'\|_{\rm HS}^2.
\end{aligned}
\tag{9}
\]

The last step is the weighted graph-Laplacian estimate. Integrating (9) along `D^0+tH`, whose gap is at least `r_D`, yields

\[
\|P_DZ-Z\|_{\rm HS}
\le\frac{2\tau\|H\|_{\rm HS}}{r_D}
\le4\kappa\tau,
\qquad
\rho(P_DZ)\le(1+4\kappa)\tau.
\tag{10}
\]

These bounds use the row amplitudes of `Z`, not its possibly large total Hilbert–Schmidt norm. Separately, the angle between each `d^0_ij` and `d_ij` gives

\[
\|(P_D-I)|_{V_0}\|_{\rm HS\to HS}
\le\max_{ij\text{ fast}}
\frac{|h_i-h_j|}{|d^0_{ij}|}
\le\sqrt2\kappa.
\tag{11}
\]

All these estimates include all nine spatial directions and both root orientations.

## Orbit derivative without an upper gap

The leading linear map from the full parameter space to the ambient Hermitian tuple space is

\[
\mathcal L(\delta q,\delta H,\delta A,\delta Z)
=i[\Omega_0^{-1}\delta q,D^0]
+\delta H+\delta A+\delta Z.
\tag{12}
\]

Its four images are respectively fast longitudinal, diagonal, slow off diagonal, and fast `D^0`-normal. They are mutually orthogonal. The weighted definition of `q` gives
`||i[Ω_0^(-1)δq,D^0]||_HS=||δq||_HS`.
Hence `L` is an isometry between real spaces of the same dimension

\[
\mathfrak d=9(N^2-1).
\tag{13}
\]

The crucial estimate is

\[
\left\|D_q\bigl(e^{iK}D^0e^{-iK}\bigr)[\delta q]
-i[\Omega_0^{-1}\delta q,D^0]\right\|_{\rm HS}
\le\frac{2\|q\|_{\rm HS}}r\|\delta q\|_{\rm HS}.
\tag{14}
\]

Here is a direct proof that avoids multiplying by `||D^0||`. Put `A_K=i ad_K` and `δK=Ω_0^(-1)δq`. Differentiating the exponential gives

\[
D_q(e^{A_K}D^0)[\delta q]
=\int_0^1 e^{(1-s)A_K}
i[\delta K,e^{sA_K}D^0]\,ds.
\tag{15}
\]

Simultaneous conjugation is unitary in tuple Hilbert–Schmidt norm. Therefore
`||(e^(sA_K)−I)D^0||≤s||i[K,D^0]||=s||q||`.
The part of (15) with `D^0` in the inner commutator differs from the leading term by at most `||K||_op||δq||`. The remaining part is at most `||q||||δK||_op`. Both are bounded by `||q||||δq||/r`, proving (14).

For any fixed Hermitian tuple `W`, the commutator column estimate `||[δK,W]||_HS≤2rho(W)||δK||_HS`, applied inside the same integral, gives

\[
\|D_q(e^{iK}We^{-iK})[\delta q]\|_{\rm HS}
\le\frac{2\rho(W)}r\|\delta q\|_{\rm HS}.
\tag{16}
\]

This step uses unitary invariance of `rho`, so it too requires no upper-gap bound. Taking `W=H+A+P_DZ` and using (7), (10), and (5), the `q` part of the derivative error obeys

\[
\|D_q\Phi-\mathcal L_q\|
\le4\kappa+\frac{2(\alpha+\tau)}r+\frac{8\kappa\tau}r
\le7\kappa.
\tag{17}
\]

For the other three variables, conjugation differs from the identity by at most `2||K||_op≤2κ` on tuple Hilbert–Schmidt space. Equations (9) and (11) then show

\[
\begin{aligned}
\|(D_{H,A,Z}\Phi-\mathcal L_{H,A,Z})
[\delta H,\delta A,\delta Z]\|
&\le2\kappa\|\delta(H,A,Z)\|
+\sqrt2\kappa\|\delta Z\|
+\frac{4\tau}r\|\delta H\|\\
&\le(2+\sqrt{18})\kappa\|\delta(H,A,Z)\|
<7\kappa\|\delta(H,A,Z)\|.
\end{aligned}
\tag{18}
\]

Combining the orthogonal input sectors by Cauchy–Schwarz proves the uniform derivative estimate

\[
\boxed{\qquad
\|D\Phi-\mathcal L\|\le\sqrt{98}\kappa<\varepsilon,
\qquad \varepsilon:=10\kappa\le\frac14.
\qquad}
\tag{19}
\]

The exponential calculation automatically includes the slow color components generated by nested commutators of fast angles. It does not assume that the fast color span exponentiates to a subgroup.

## Injectivity and inverse neighborhood

Since the parameter domain (6) is convex, integrate (19) along the straight segment joining any two parameter points `x,x'`. The isometry (12) gives

\[
\boxed{\qquad
(1-\varepsilon)\|x-x'\|
\le\|\Phi(x)-\Phi(x')\|_{\rm HS}
\le(1+\varepsilon)\|x-x'\|.
\qquad}
\tag{20}
\]

Thus `Phi` is injective on the entire domain, including its full frozen Gram cap and full slow row cap. This is a controlled global statement on the displayed local parameter domain, rather than an invocation of an unquantified inverse-function theorem.

For an explicit image neighborhood, fix `x_0=(q_0,H_0,A_0,Z_0)` in the domain and put

\[
\begin{aligned}
\eta(x_0)=\min\{&\kappa r-\|q_0\|,
\kappa r-\|H_0\|,\\
&\sigma-\max_i(\sum_{I,j}|A_{0,I,ij}|^2)^{1/2},
\tau-\rho(Z_0)\}.
\end{aligned}
\tag{21}
\]

Constraints on zero-dimensional factors may be omitted. Any parameter Hilbert ball of radius strictly less than `eta(x_0)` lies inside the domain. Equation (19), composed with `L^(-1)`, makes the nonlinear remainder Lipschitz with constant `ε<1`. The contraction mapping on such a closed ball solves the inverse equation for every target at distance less than `(1−ε)` times its radius. Therefore

\[
B_{\rm HS}\bigl(\Phi(x_0),(1-\varepsilon)\eta(x_0)\bigr)
\subset\Phi(\mathcal U).
\tag{22}
\]

The inverse is smooth, and its differential norm is at most `(1−ε)^(-1)`. At `q_0=H_0=0`, its center is exactly `D^0+A_0+Z_0`. The center `Z_0` can be any interior point of the complete frozen Gram cap, with Hilbert–Schmidt norm of order `√N τ`.

## Metric and measure

The differential comparison yields the explicit pullback metric and Euclidean Jacobian bounds

\[
(1-\varepsilon)^2I
\le(D\Phi)^*D\Phi\le(1+\varepsilon)^2I,
\qquad
(1-\varepsilon)^{\mathfrak d}
\le J_q:=|\det_{\mathbb R}D\Phi|
\le(1+\varepsilon)^{\mathfrak d}.
\tag{23}
\]

In particular,

\[
\frac{|\log J_q|}{N^2}\le18\varepsilon.
\tag{24}
\]

The change from `q` to ordinary fast angles `K` contributes the exact leading orbit factor

\[
\det_{\mathbb R}\Omega_0
=\prod_{\{i,j\}\in E_f}(\omega^0_{ij})^2,
\qquad
dX=(\det_{\mathbb R}\Omega_0)J_q\,
dK\,dH\,dA\,dZ.
\tag{25}
\]

The possibly large fast gaps occur in this explicit factor; they do not enter the relative error bound (24).

For comparison with physical fiber coordinates, the angle `theta_ij` between `d^0_ij` and `d_ij` satisfies `sin(theta_ij)≤√2κ` and has positive cosine. The restriction `P_D:V_0→V_D` is an isomorphism. At each root its complex singular values are seven copies of one and one copy of `cos(theta_ij)`. Hence its real fiber determinant is

\[
j_P(D)=\prod_{\{i,j\}\in E_f}\cos^2\theta_{ij},
\qquad
(1-2\kappa^2)^{|E_f|}\le j_P(D)\le1.
\tag{26}
\]

Let `dY_D` mean Euclidean Lebesgue measure on the physical fiber `V_D`, disintegrated against `dH dA`. This is a product of base and fiber measures, not the induced volume of the bundle as an embedded submanifold. The triangular change `(H,Z)↦(H,P_DZ)` gives the exact formula

\[
\boxed{\qquad
dX=(\det_{\mathbb R}\Omega_0)\frac{J_q}{j_P(D)}
\,dK\,dH\,dA\,dY_D,
\qquad
\frac{|\log(J_q/j_P)|}{N^2}
\le18\varepsilon+2\kappa^2.
\qquad}
\tag{27}
\]

Thus the measure has an explicit gap factor and a controlled relative Jacobian. These are ambient coordinate measures; they have not yet been converted into a singlet quotient measure.

## Actual Gram cap

Equation (10) maps the reference cap into the actual enlarged cap `rho(Y)<(1+4κ)τ`. There is also a dimension-independent inverse inclusion. For `Y∈V_D`, write `n=d/|d|`, `n_0=d^0/|d^0|` on a fast root. The unique preimage in `V_0` is

\[
Z_{ij}=Y_{ij}
-n_{ij}\frac{n^0_{ij}\cdot Y_{ij}}{n^0_{ij}\cdot n_{ij}},
\qquad
P_DZ=Y.
\tag{28}
\]

Since `d·Y=0`, one has `d^0·Y=−(h_i−h_j)·Y`. Applying the same row-weighted incidence estimate as in (9) gives

\[
\|Z-Y\|_{\rm HS}
\le\frac{2\kappa}{\sqrt{1-2\kappa^2}}\rho(Y),
\qquad
\rho(Z)\le
\left(1+\frac{2\kappa}{\sqrt{1-2\kappa^2}}\right)\rho(Y).
\tag{29}
\]

Consequently, enlarging the reference value of `tau` by the displayed `1+O(κ)` factor includes an entire prescribed actual Gram cap at every diagonal point in the patch. Restricting the already injective chart to that actual cap is valid even if its preimage is not convex. The convexity was used for the larger domain (6).

## Ordinary-angle metric obstruction

An ordinary small `K` ball alone does not give the uniform reference-weighted metric control established above. This can already be seen at rank three, with every root fast. Take only one nonzero spatial component of `D^0`, equal to `diag(0,M,r)` after trace removal, with `M≥2r`. Let

\[
K=\theta(E_{23}+E_{32}),
\qquad
\delta K=E_{13}+E_{31}.
\tag{30}
\]

The body derivative of the exponential uses

\[
\int_0^1\operatorname{Ad}_{e^{-itK}}\delta K\,dt
=\frac{\sin\theta}{\theta}(E_{13}+E_{31})
+\frac{1-\cos\theta}{\theta}i(E_{12}-E_{21}).
\tag{31}
\]

The two displayed Hermitian root vectors are orthogonal, each with squared Hilbert–Schmidt norm two, and their diagonal gaps are respectively `r` and `M`. Therefore

\[
\frac{\|D_K(\operatorname{Ad}_{e^{iK}}D^0)[\delta K]\|_{\rm HS}^2}
{\|\Omega_0\delta K\|_{\rm HS}^2}
=\left(\frac{\sin\theta}{\theta}\right)^2
+\left(\frac Mr\right)^2
\left(\frac{1-\cos\theta}{\theta}\right)^2.
\tag{32}
\]

For fixed nonzero small `theta`, the ordinary angle norm is `||K||_HS=√2|theta|`, while (32) diverges as `M/r→∞`. Thus a uniform upper metric bound relative to the fixed `Ω_0` metric cannot hold on such ordinary angle balls. This is a metric counterexample, not a claim that those balls always fail injectivity. The weighted neighborhood (6) excludes precisely these large weighted angles.

## Consolidated source review

Lacia independently read all 23 numbered displays in the [consolidated coordinate theorem](live-graph-slice-coordinate18.md). All pass, including the convex full-cap domain and constants, inverse-cap inclusion, finite-angle injectivity, image neighborhood, product-fiber volume formula, intrinsic kinetic inequality with fast coefficient one, and ordinary-angle metric example.

The zero-angle density was checked directly as well: eliminate the slow and fast-normal columns of the differential, use `n_Y^*O_D=Π_diag O_Y`, and obtain the residual `I+L_a−C_Y^*C_Y`. A normalized real/imaginary root pair contributes `4|Y_ij|²/ω_ij²` to the trace of `C_Y^*C_Y`, agreeing with the source's ordered-root factor two. Its logarithm-series estimate is valid under the stated operator-norm bound. The intrinsic kinetic estimate is orthogonal projection onto the horizontal and normal tangent ranges, so it retains fast coefficient one without imposing a Gauss condition. These checks do not assert a density-flattening estimate or a physical singlet heat theorem.

The relative logarithmic volume error is the logarithm of `J_q/j_P`, divided by `N²`. The explicit leading gap product is a separate measure factor and is not claimed to vanish.

## Vanishing allowance and scope

Taking `κ=κ(r)→0`, subject to `α+τ≤κ(r)r`, makes the metric error and the logarithm of the relative Jacobian divided by `N²` tend to zero. For bounded amplitudes one can take, for example, `κ(r)=C/r` with fixed `C≥α+τ` and sufficiently large `r`, obtaining fixed physical radii for `q,H`; or choose `κ(r)=r^(-1/2)` for expanding physical radii. A fixed positive `κ` gives a uniform bounded distortion, not a vanishing one.

All decisive estimates were independently checked: the physical projector derivative, full-cap convexity and row bound, the no-upper-gap Duhamel estimate, the derivative constant, injectivity, measure factor, inverse cap estimate, and the ordinary-angle metric example. No frozen source was edited.

This chart supplies an actual local injectivity, metric, and ambient measure statement over the complete bounded-amplitude fiber. It does not supply a global cover or control the number of base patches. The exact leading orbit factor in (25) has not been removed from the physical measure. The full Gauss constraint, its fermionic orbital action, the induced singlet isometry and connection, and the heat comparison on that physical domain must still be constructed. In particular, no independent slow gauge algebra or fast gauge subgroup is assumed.
