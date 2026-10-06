# Frozen fast boson spectral estimate

This note addresses the spectral part of the [sparse graph heat task](live-graph-heat-task18.md), with the [entry](../ENTRY.md) and [problem](../input/problem.md) retained as the overall objective. It uses the frozen [graph form](../work/sparse-root-graph-form.md) and [leakage transport](../work/sparse-root-graph-shift.md). The result below concerns the actual `A`-dependent fast curl on the frozen `D`-transverse fast space. It includes its root mixing and proves a zero-point comparison without any upper bound on the fast gaps.

The signed-curvature extension below also proves a heat bound for the actual complete two-square frozen bosonic potential, with coefficient one on its slow-output constant. This extension assumes an upper bound on slow-edge gaps and uses no fast Gram cap. Its spectral and affine allowances are `O(N²/r)` at fixed graph and amplitude parameters.

The result is a frozen bosonic spectral statement. It neither eliminates physical longitudinal modes by Gauss law nor identifies the complete interacting reference with an oscillator. Every fermionic term, slow derivative connection, and chain-rule term of the complete reference still requires its own comparison.

## Space and normalization

Fix `B=D+A`, where `D` is a real diagonal nine-tuple and `A` is Hermitian, supported on the slow off-diagonal graph, with zero diagonal. Keep the graph fixed. For every fast root let

\[
d_{ij}=d_i-d_j,\qquad \omega_{ij}=|d_{ij}|\ge r>0.
\tag{1}
\]

Let `E_f` be the set of unordered fast roots. Define the real Hilbert space

\[
V=\left\{Y:\ Y_{ji}=\overline{Y_{ij}},\quad
Y_{ij}\in\mathbb C^9,\quad d_{ij}\cdot Y_{ij}=0,\quad
Y_{ij}=0\ \text{off the fast roots}\right\}.
\]
\[
\|Y\|_V^2=\sum_{ij\ {\rm fast,\ ordered}}|Y_{ij}|^2,
\qquad m:=\dim_{\mathbb R}V=16|E_f|.
\tag{2}
\]

Let `W` be the real Hilbert space of Hermitian fast-output spatial two-forms, with norm summed over `I<J` and ordered color roots. Define the actual curl maps from `V` to `W` by

\[
(T_0Y)_{ij}=-i\,d_{ij}\wedge Y_{ij},
\qquad
T_AY=F\{-i([A_I,Y_J]+[Y_I,A_J])\}_{I<J},
\qquad T=T_0+T_A.
\tag{3}
\]

All adjoints and traces below are those of these real physical Hilbert spaces. The `A`-dependent map need not be complex-linear after one chooses only one orientation of every Hermitian root; no complex trace convention is presumed.

Let `Ω` act on the entire transverse root space at `ij` by the scalar `ω_ij`. Since `|d∧y|²=|d|²|y|²` when `d·y=0`,

\[
T_0^*T_0=\Omega^2,
\qquad
U_0:=T_0\Omega^{-1},
\qquad U_0^*U_0=I_V.
\tag{4}
\]

Thus `U_0:V→W` is an isometry, diagonal in the unordered color-root decomposition. Both physical metrics already count conjugate root orientations, so (4) has no extra factor of two.

## Vanishing diagonal block

The key cancellation is exact:

\[
\boxed{\qquad
\operatorname{Tr}_{\mathbb R}(U_0^*T_A)=0.
\qquad}
\tag{5}
\]

To prove it, fix an unordered fast root `e={i,j}` and allow `Y` to have support only on the two color entries `ij,ji`. The `ij` entry of the mixed commutator is

\[
\begin{aligned}
(T_AY)_{IJ,ij}=-i\sum_k\bigl(&
A_{I,ik}Y_{J,kj}-Y_{J,ik}A_{I,kj}\\
&+Y_{I,ik}A_{J,kj}-A_{J,ik}Y_{I,kj}\bigr).
\end{aligned}
\tag{6}
\]

The only possible nonzero terms involving `Y_ij` would multiply `A_ii` or `A_jj`, which vanish. No term in (6) uses `Y_ji` at the same output root. Therefore the block of `T_A` from the input root `e` to the output root `e` is zero, including both real root coordinates and every spatial component. The output restriction `F` does not alter this fact.

Restricting the input root to `d_ij^⊥`, or composing the output with the rootwise adjoint of `U_0`, cannot create a previously zero color-root block. Thus every diagonal block of `U_0^*T_A` on `V` is zero. Summing the real traces of those blocks proves (5), for arbitrary rootwise choices of transverse orthonormal frames.

## Nuclear trace bound

The nuclear norm of a real rectangular map has the variational lower bound
`Tr_R|T|≥Tr_R(U^*T)` for any contraction `U:V→W`. Taking the isometry `U_0` in (4), equation (5) gives

\[
\boxed{\qquad
\operatorname{Tr}_{\mathbb R}\sqrt{T^*T}
\ge\operatorname{Tr}_{\mathbb R}(U_0^*T)
=\operatorname{Tr}_{\mathbb R}\Omega.
\qquad}
\tag{7}
\]

For completeness, the variational inequality follows by writing the polar decomposition `T=U_T|T|`: in an orthonormal eigenbasis of `|T|`, each real scalar matrix element of `U^*U_T` is at most one, so `Tr_R(U^*T)≤Tr_R|T|`. No perturbation expansion is used in (7), and no smallness or upper-frequency hypothesis is needed for this trace bound itself.

Equation (7) compares the sum of frequencies. It does not state that each frequency is unchanged, or that each singular value of `T` dominates a correspondingly ordered diagonal frequency.

## Gap and scalar quadratic subtraction

Assume the vertex cap `s_i^A=Σ_{I,j}|A_I,ij|²≤σ²`, and let `Δ` be the maximum slow degree. The checked mixed-commutator bound gives

\[
\|T_A\|\le b:=2\sqrt\Delta\,\sigma,
\qquad
s_{\min}(T)\ge g:=r-b.
\tag{8}
\]

The second statement follows from `||TY||≥||T_0Y||−||T_AY||≥(r−b)||Y||`. Suppose `g>0`, and take a scalar `κ²` with `0≤κ²<g²`. Set

\[
K=T^*T-\kappa^2I_V,
\qquad
\nu_*:=\sqrt{g^2-\kappa^2}>0,
\qquad
E_{\rm zp}:=\frac{m\kappa^2}{2(g+\nu_*)}.
\tag{9}
\]

Every singular value `s` of `T` satisfies `s≥g`, and

\[
s-\sqrt{s^2-\kappa^2}
=\frac{\kappa^2}{s+\sqrt{s^2-\kappa^2}}
\le\frac{\kappa^2}{g+\nu_*}.
\tag{10}
\]

Combining this scalar identity with (7) proves

\[
\boxed{\qquad
K\ge\nu_*^2 I_V,
\qquad
\frac12\operatorname{Tr}_{\mathbb R}\sqrt K
\ge\frac12\operatorname{Tr}_{\mathbb R}\Omega-E_{\rm zp}.
\qquad}
\tag{11}
\]

This estimate uses only the lower gap and the bounded perturbation `b`. Arbitrarily large fast gaps cause no loss. The physical diagonal zero-point normalization is

\[
\frac12\operatorname{Tr}_{\mathbb R}\Omega
=8\sum_{\{i,j\}\in E_f}\omega_{ij}.
\tag{12}
\]

## Relation to the retained slow-output square

The scalar subtraction in (9) can arise while retaining the signed curvature inside a valid potential comparison. Put `C_s=S C_BB` and `Q(Y)=S C_YY`, in the notation of the frozen source. On the actual Gram cap `rho(Y)=||Σ_IY_I²||op^(1/2)≤τ`, the commutator inequality gives `||Q(Y)||²≤2τ²||Y||²`. Therefore, for `0<ε<1`,

\[
\begin{aligned}
\|C_s+Q(Y)\|^2
&\ge(1-\varepsilon)\|C_s\|^2
-(\varepsilon^{-1}-1)\|Q(Y)\|^2\\
&\ge(1-\varepsilon)\|C_s\|^2-\kappa^2\|Y\|^2,
\qquad
\kappa^2=2(\varepsilon^{-1}-1)\tau^2.
\end{aligned}
\tag{13}
\]

Thus the signed slow-output quadratic curvature has not been deleted. Equation (13) bounds the complete square on its stated cap, retaining a specified fraction of `||C_s||²`. Its effect on the frozen fast quadratic spectrum is exactly of the form treated in (9)–(11). The affine fast leakage in `||TY+L||²` changes the oscillator center and scalar constant; it does not change the quadratic frequency matrix `K`. That affine constant must be accounted for separately.

With `τ²=L_0²/r`, fixed `Δ,σ,L_0`, and fixed `ε∈(0,1)`, one has `κ²=O(r^(-1))`, `g=r−O(1)`, and `E_zp=O(m/r²)`. If `ε` also varies, the explicit formula (9), rather than that fixed-parameter asymptotic, applies.

## Frozen oscillator consequence

In physical orthonormal real coordinates on `V`, consider only the quadratic bosonic oscillator

\[
H_K=\frac{|P|^2}{2N}+\frac N2\langle Y,KY\rangle,
\qquad P=-i\nabla_Y.
\tag{14}
\]

Let `ν_1,…,ν_m` be the eigenvalues of `sqrt(K)` and `N_K` its total occupation operator. Its exact oscillator diagonalization and (11) imply

\[
H_K-\frac12\operatorname{Tr}_{\mathbb R}\Omega
\ge\nu_*N_K-E_{\rm zp}.
\tag{15}
\]

For `β>0`, its full bosonic trace therefore obeys the same-rank bound

\[
\begin{aligned}
\operatorname{Tr}_{L^2(V)}
\exp\!\left[-\beta\left(H_K-\tfrac12\operatorname{Tr}_{\mathbb R}\Omega\right)\right]
&=\exp\!\left[\frac\beta2\operatorname{Tr}_{\mathbb R}(\Omega-\sqrt K)\right]
\prod_{\ell=1}^m(1-e^{-\beta\nu_\ell})^{-1}\\
&\le e^{\beta E_{\rm zp}}(1-e^{-\beta\nu_*})^{-m}.
\end{aligned}
\tag{16}
\]

The scalar subtraction in (15)–(16) is a displayed comparison baseline. It is not a change in the physical BFSS Hamiltonian or its regulator prescription. Equations (15)–(16) do not replace the full fermionic operator by that scalar. A comparison with the complete fast Clifford sector, slow derivative connection, paired half-Yukawa term, and chain-rule fermionic term remains necessary before using this oscillator estimate for the complete reference.

## Actual signed curvature

For the stronger comparison, let `C_s=S C_BB` as above, and extend its spatial indices antisymmetrically. Define the ambient real symmetric map and its compression to the actual fast transverse space by

\[
(\mathcal RY)_I=i\sum_J[C_{{\rm s},IJ},Y_J],
\qquad
R=P_V\mathcal R|_V,
\qquad
\langle Y,RY\rangle
=2\langle C_{\rm s},C_{YY}\rangle_\wedge.
\tag{17}
\]

The last identity follows directly from cyclicity of the trace and antisymmetry in `I,J`. The ambient map need not preserve the fast transverse space, so the compression in (17) is part of the definition.

Assume, in this section, the additional slow-edge condition `|d_ik|≤a r` whenever `ik` is slow. Set `c_ik=|(C_s)_ik|` in the spatial two-form norm. The diagonal–slow commutator contributes at most `a r|a_ik|` at a slow root. The quadratic slow commutator has the row majorant `Σ_k|a_ik||a_kj|`, including its diagonal entries. Therefore

\[
\max_i\sum_k c_{ik}
\le a r\sqrt\Delta\,\sigma+\Delta\sigma^2,
\qquad
\boxed{\ \|R\|\le h:=2a r\sqrt\Delta\,\sigma+2\Delta\sigma^2.\ }
\tag{18}
\]

To justify the operator constant, each complex spatial skew matrix with coefficients `(C_s,IJ)_ik` has operator norm at most its two-form norm `c_ik`, by the dual wedge inequality. Applying the scalar row/column majorant `(c_ik)` to the left and right color multiplication parts of (17) bounds each part by `max_iΣ_k c_ik`. Their sum gives the factor two. Hermiticity makes this majorant symmetric. Orthogonal compression cannot increase the norm.

The first-order curvature trace vanishes exactly:

\[
\boxed{\qquad
\operatorname{Tr}_{\mathbb R}(\Omega^{-1}R)=0.
\qquad}
\tag{19}
\]

For each unordered fast root, choose a real orthonormal basis `u` of `d_ij^⊥`, and either normalized real or imaginary Hermitian root color `t`. The physical orthonormal vectors on `V` are `Y_I=u_I t`. Their spatial matrix components all commute, so `C_YY=0` on every such vector and its diagonal quadratic value in (17) is zero. The weight `Ω^(-1)` is constant on each root block. Summing those diagonal values proves (19). In particular, this trace statement does not require deleting the Cartan part of `C_s`.

## Weighted square-root remainder

The following proof keeps the signed matrix `R`. Assume `b<r` and

\[
\lambda_R:=(r-b)^2-h>0,
\qquad
c_R:=\lambda_R/r^2\in(0,1],
\qquad
K_R:=T^*T+R.
\tag{20}
\]

Since `||TY||≥(1−b/r)||ΩY||` and `R≥−hI≥−(h/r²)Ω²`, one has `K_R≥c_R Ω²≥λ_R I`. The separate condition `b<r` is essential to this triangle-inequality argument.

Write `E=T_A`, `P=U_0^*E`, `Q_0=E^*E+R`, and `δ=K_R−Ω²`. Then

\[
\delta=\Omega P+P^*\Omega+Q_0,
\qquad
\frac12\operatorname{Tr}_{\mathbb R}(\Omega^{-1}\delta)
=\frac12\operatorname{Tr}_{\mathbb R}(\Omega^{-1}E^*E)\ge0.
\tag{21}
\]

Here the two cancellations are (5) and (19). Let `A_0=Ω²`, `R_A(t)=(A_0+tI)^(-1)`, and `R_K(t)=(K_R+tI)^(-1)`. The square-root integral and the exact second resolvent identity give

\[
\begin{aligned}
\operatorname{Tr}_{\mathbb R}\sqrt{K_R}
={}&\operatorname{Tr}_{\mathbb R}\Omega
+\frac12\operatorname{Tr}_{\mathbb R}(\Omega^{-1}\delta)\\
&-\frac1\pi\int_0^\infty t^{1/2}
\operatorname{Tr}_{\mathbb R}
\bigl(R_A(t)\delta R_K(t)\delta R_A(t)\bigr)\,dt.
\end{aligned}
\tag{22}
\]

The remainder integrand is nonnegative. Since `K_R≥c_R A_0` with `0<c_R≤1`, one has `R_K(t)≤c_R^(-1)R_A(t)`. In an orthonormal eigenbasis of `Ω`, the scalar integral is

\[
\int_0^\infty
\frac{t^{1/2}\,dt}{(t+\omega_i^2)^2(t+\omega_j^2)}
=\frac{\pi}{2\omega_i(\omega_i+\omega_j)^2}.
\tag{23}
\]

This follows, for example, by differentiating `∫_0^∞t^(1/2)/((t+u²)(t+v²))dt=π/(u+v)` with respect to `u²`. Symmetrizing the sum under `i↔j`, using self-adjointness of `δ`, gives

\[
\operatorname{Tr}_{\mathbb R}\sqrt{K_R}
\ge\operatorname{Tr}_{\mathbb R}\Omega
-\frac1{4c_R}\mathcal W(\delta),
\qquad
\mathcal W(X)=\sum_{i,j}
\frac{|X_{ij}|^2}{\omega_i\omega_j(\omega_i+\omega_j)}.
\tag{24}
\]

The indices in (23)–(24) run over all `m` real transverse coordinates, including frequency multiplicity; they are not color indices. Weighted Cauchy–Schwarz gives

\[
\begin{aligned}
\mathcal W(\Omega P+P^*\Omega)
&\le2\operatorname{Tr}_{\mathbb R}(\Omega^{-1}P^*P)
\le\frac{2mb^2}{r},\\
\mathcal W(Q_0)&\le\frac{m(b^2+h)^2}{2r^3},\\
\mathcal W(\delta)&\le\frac{4mb^2}{r}
+\frac{m(b^2+h)^2}{r^3}.
\end{aligned}
\tag{25}
\]

For the first inequality, apply `|ω_i P_ij+ω_j overline(P_ji)|²≤(ω_i+ω_j)(ω_i|P_ij|²+ω_j|P_ji|²)` termwise. The last line uses the squared triangle inequality with factor two. Thus

\[
\boxed{\quad
\operatorname{Tr}_{\mathbb R}\sqrt{K_R}
\ge\operatorname{Tr}_{\mathbb R}\Omega-D_R,
\qquad
D_R:=\frac m{c_R}\left[
\frac{b^2}{r}+\frac{(b^2+h)^2}{4r^3}\right].
\quad}
\tag{26}
\]

This `D_R` is a trace loss; the bosonic zero-point loss is `D_R/2`. The estimate is uniform in the largest eigenvalue of `Ω`.

## Complete frozen bosonic comparator

Consider now the actual full-space bosonic fiber operator, before introducing any fast Gram cap:

\[
\mathcal B_{D,A}
=\frac{|P_Y|^2}{2N}
+\frac N2\|TY+L\|_\wedge^2
+\frac N2\|C_{\rm s}+S C_{YY}\|_\wedge^2,
\qquad
V_{\rm s}=\frac N2\|C_{\rm s}\|_\wedge^2.
\tag{27}
\]

Expanding its slow-output square gives the exact signed term (17) and the nonnegative quartic `N||S C_YY||²/2`. The latter stays in the definition (27); its nonnegativity is used in the following lower comparison. Put `q=T^*L` and `z_R=K_R^(-1)q`. The affine completion and its bound are

\[
\begin{aligned}
\|TY+L\|^2+\langle Y,RY\rangle
&=\langle Y+z_R,K_R(Y+z_R)\rangle
+\|L\|^2-\langle q,K_R^{-1}q\rangle,\\
\|L\|^2-\langle q,K_R^{-1}q\rangle
&\ge-\frac h{\lambda_R}\|L\|^2.
\end{aligned}
\tag{28}
\]

Indeed `K_R≥T^*T−hI>0`, so `T K_R^(-1)T^*≤T(T^*T−hI)^(-1)T^*≤(1+h/λ_R)I`. The positive `||L||²` in (28) is retained before taking this bound; it cancels the unsuppressed part of the negative affine completion.

Let `ν_j^R` be the `m` eigenvalues of `sqrt(K_R)`, and let `n_j^R` be the centered oscillator number operators with center `−z_R` and frequencies `ν_j^R≥sqrt(λ_R)`. Combining (26)–(28) yields the actual all-state bosonic estimate

\[
\boxed{\quad
\mathcal B_{D,A}
\ge V_{\rm s}+E_D+\sum_{j=1}^m\nu_j^R n_j^R-E_R,
\qquad
E_D=\tfrac12\operatorname{Tr}_{\mathbb R}\Omega,
\qquad
E_R:=\frac{D_R}{2}+\frac{Nh\|L\|_\wedge^2}{2\lambda_R}.
\quad}
\tag{29}
\]

The inequalities are first on the compact smooth core and then on the Friedrichs forms. The positive oscillator lower bound ensures compact resolvent. By the min–max principle and the full oscillator trace,

\[
\boxed{\quad
\operatorname{Tr}_{L^2(V)}
e^{-\beta(\mathcal B_{D,A}-V_{\rm s}-E_D)}
\le e^{\beta E_R}
\prod_{j=1}^m(1-e^{-\beta\nu_j^R})^{-1}
\le\frac{e^{\beta E_R}}
{(1-e^{-\beta\sqrt{\lambda_R}})^m}.
\quad}
\tag{30}
\]

The same upper bound holds for Dirichlet restrictions to arbitrary open subdomains by zero extension and min–max. Tensoring a spectator space preserves the form comparison; a trace that also includes such a spectator receives its dimension factor. Equation (30) is the bosonic trace only.

Using `||L||²≤Nμσ⁴`, `m≤8N(N−1)`, and (18), at fixed `a,Δ,μ,σ` and large `r` one has `c_R→1`, `lambda_R=r²−O(r)`, `D_R=O(N²/r)`, and

\[
\frac{E_R}{N^2}=O(r^{-1}).
\tag{31}
\]

This stronger result retains coefficient one on `V_s`, uses no fast Gram cap, and requires no upper fast-gap bound. The additional upper bound is only on slow-edge diagonal differences, as specified before (18). It does not alter the physical thermal subtraction convention: `V_s+E_D` are explicit comparison constants at fixed `D,A`.

## Inverse-frequency kinetic penalty

The signed-curvature oscillator also absorbs a normal-fiber inverse-frequency kinetic penalty. Let

\[
\gamma_R:=\sqrt{(1+b/r)^2+h/r^2},
\qquad G_R=\sqrt{K_R},
\qquad
T_{\Omega^{-1}}=\frac1{2N}\langle P_Y,\Omega^{-1}P_Y\rangle.
\tag{32}
\]

The upper triangle estimate gives `K_R≤γ_R² Ω²`. Operator monotonicity of the square root and order reversal of the inverse imply `Ω^(-1)≤γ_R G_R^(-1)`. In the actual centered oscillator coordinates, `p_j²/(2Nν_j^R)≤n_j^R+1/2`; translation of the center does not change momenta. Consequently, for `η≥0` with `ηγ_R<sqrt(lambda_R)`,

\[
\begin{aligned}
T_{\Omega^{-1}}&\le\gamma_R\sum_j(n_j^R+1/2),\\
\mathcal B_{D,A}-\eta T_{\Omega^{-1}}
&\ge V_{\rm s}+E_D
+\sum_j(\nu_j^R-\eta\gamma_R)n_j^R
-E_R-\frac{\eta\gamma_Rm}{2}.
\end{aligned}
\tag{33}
\]

No commutation of `Ω` and `G_R` is assumed. The gap condition implies `η<r`, so the left side retains a strictly positive kinetic form. The resulting actual bosonic heat estimate is

\[
\boxed{\quad
\operatorname{Tr}_{L^2(V)}
e^{-\beta(\mathcal B_{D,A}-\eta T_{\Omega^{-1}}-V_{\rm s}-E_D)}
\le\frac{\exp[\beta(E_R+\eta\gamma_Rm/2)]}
{(1-e^{-\beta(\sqrt{\lambda_R}-\eta\gamma_R)})^m}.
\quad}
\tag{34}
\]

This also holds on Dirichlet subdomains. For an allowance `η=O(r^(-1/2))`, the added scalar cost per `N²` is `O(r^(-1/2))` at fixed graph parameters. Equation (34) treats the normal-fiber penalty only; it does not discard any longitudinal component of the connection in the unreduced physical problem.

## Verification and scope

An independent analytic checker verified the root-block cancellation, the real physical isometry, the nuclear trace inequality, the scalar-subtraction constant in (11), and the zero-point normalization (12). The proof includes arbitrary rootwise transverse spatial projections and every physical real root coordinate. No upper bound on the total diagonal spread or on fast gaps appears.

The signed-curvature extension was independently checked at the level of its compressed curvature map, norm constant, weighted trace cancellation, exact resolvent remainder and scalar kernel, weighted Cauchy–Schwarz constant, affine residual, and complete bosonic heat comparison. In particular, the checker verified the factor one half between the trace loss `D_R` and its zero-point cost. The inverse-frequency kinetic bridge was also checked with the signed-curvature value of `gamma_R` in (32).

The space `V` is a frozen transverse normal-fiber space. Passing from the original BFSS coordinate space to this fiber requires the actual longitudinal Gauss reduction and induced kinetic form; neither is supplied by defining `V`. The fixed-graph translation from the frozen source retains its full connection throughout the complete operator. The present result is a spectral ingredient for that comparison, not a physical heat theorem for the full interacting reference.
