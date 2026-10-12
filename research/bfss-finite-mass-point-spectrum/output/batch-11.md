# Eleventh research batch

2026-10-12. **Physics Atlas #70 remains unresolved.** This batch strengthens the conditional natural-core result, constructs an actual weighted physical reconstruction, and obtains a local ordered-block Hamiltonian Schur form. It also identifies two precise limits: an averaged fast ground line need not be simple everywhere, and a three-halves source weight does not by itself control an internal threshold. The new deductions have complete local derivations but have not received a separate independent review.

The target remains exact positive point spectrum at strictly increasing rank with $2N\varepsilon\to\mu^2\in(0,\infty)$. None of the finite-dimensional trial spaces or spectral-window estimates below supplies such an atom.

## Natural core

Let $\lambda_j(R)$ denote the ordered physical Dirichlet eigenvalues on the ball of radius $R$, including all rotation types and parities, and put $L=R_1-R_0$. The previous persistence theorem has a quantitative alternative. For fixed $b,\epsilon>0$ and $j\le255$,

$$
\lambda_j(R_0)\le\frac b{2N},
\qquad
\lambda_{256}(R_1)\ge\frac{b+\epsilon}{2N}
\quad\Longrightarrow\quad
\lambda_j(R_1)\le\frac{C_{\epsilon/b}}{L^2}.
\tag{1}
$$

The proof first gives a scale-uniform bound for the time, measured in radius, spent by a low level in a fixed energy-ratio band. Summing geometric energy bands gives (1) without a logarithmic loss. At natural radii $R_i=C_i s_N$, $s_N=\sqrt{N^2-1}N^{-1/6}$, the outer energy is $O(N^{-5/3})$ and its mass-scaled value is $O(N^{-2/3})$.

If $j\ge2$, these soft Dirichlet vectors also produce at least $j-1$ global positive spectral vectors with almost all their norm in the outer natural core and mass-form expectation $O(N^{-2/3})$. Remove the unique global zero state and filter the remaining vectors below a fixed $O(N^{-1})$ energy ceiling. The spectral theorem controls the lost norm. These are possible continuum packets; zero-mode uniqueness does not eliminate them. Fixed-rank local compactness gives no uniform-in-rank rate.

[Full soft-flow proof](../work/core-soft-flow.md).

### Whole packet

The propagation construction now rounds an entire positive packet upward to a multiple of 256. Fix $K<J$, $0<a_0<a\le b$, and assume

$$
\lambda_J(R_0)\le\frac b{2N},
\qquad
\lambda_{K+1}(R_1)\ge\frac a{2N},
\qquad
\lambda_K(R_1)\le\frac{a_0}{2N}\quad(K>0).
\tag{2}
$$

If $L/\sqrt N\to\infty$ and
$d=256\lceil(J-K)/256\rceil$, then

$$
\boxed{\limsup 2N\lambda_{K+d}(R_1)\le b.}
\tag{3}
$$

Only the outer lower gap is required. An additional outer upper gap
$\lambda_{J+1}(R_1)\ge(b+\delta)/(2N)$ forces $256\mid(J-K)$. Moreover, the whole isolated outer Dirichlet packet, after zero extension, is within
$C_M(1+L/\sqrt N)^{-M}$ in projection norm of a global finite-dimensional Clifford module. This module lies in a global spectral band but need not be invariant under $H_N$.

The new ingredient is an interior comparison of smooth Dirichlet and global spectral filters. For the minimal ball charge $A$, the doubled operator

$$
\mathcal D_\Omega=
\begin{pmatrix}0&A^*\\A&0\end{pmatrix},
\qquad
\mathcal D_\Omega^2=
\begin{pmatrix}H_D&0\\0&AA^*\end{pmatrix}
\tag{4}
$$

is self-adjoint. The exact charge symbol gives finite propagation with speed $1/\sqrt2$. Before a wave reaches the boundary, its interior first component agrees with the global wave. Fourier truncation yields the filter comparison with constants independent of the size of the matrix potential. This avoids imposing a common self-adjoint boundary condition on all sixteen charges.

[Packet and domain derivation](../work/core-projection-count.md).

### Entire massive window

The strongest core conclusion of this batch needs only a lower bound on the outer 256th level. Fix $0<a<b<B<\infty$. If

$$
\lambda_{256}(R_1)\ge\frac B{2N},
\qquad L>2D(a,b,B)\sqrt N,
\tag{5}
$$

then, for every fixed $m>0$,

$$
\boxed{
\left\|\mathbf1_{B_{R_0}}
\mathbf1_{[a/(2N),b/(2N)]}(H_N)\right\|
\le C_m(a,b,B)(1+L/\sqrt N)^{-m}.
}
\tag{6}
$$

There is no inner-level, zero-state, or point-spectrum premise. Each of the first 255 Dirichlet levels can spend only $O(\sqrt N)$ radius length in a slightly enlarged massive window. Some intermediate radius therefore has no Dirichlet spectrum in that window. The smooth-filter comparison then proves (6), including for the continuous global spectral subspace.

At two natural radii, (6) is smaller than any prescribed inverse power of $N$. The missing local count (5), beyond the turning region, is still the substantive hypothesis. Equation (6) improves its consequence; it does not establish that hypothesis or force norm beyond the much larger block-reduction radius.

[Window-transfer proof](../work/core-window-transfer.md).

## Physical reconstruction

Keep the radial cutoff separate from the homogeneous angular root partition. With $\psi_R=\rho_R\Psi$ and

$$
T_\alpha=J_\alpha^*U_\alpha\zeta_\alpha\chi_\alpha,
\qquad
\eta=T\psi_R,\qquad A=T^*T\le I,
\tag{7}
$$

the adjoint includes both cutoffs:
$T^*\eta=\sum_\alpha\chi_\alpha\zeta_\alpha U_\alpha^*J_\alpha\eta_\alpha$.
For coefficients supported in $B\ge R/2$,

$$
\|r^{p/2}T^*\eta\|^2
\le c_p(R)\sum_\alpha\|B^{p/2}\eta_\alpha\|^2,
\qquad
c_p(R)=(1+16/R^2)^{p/2}.
\tag{8}
$$

Pointwise Cauchy--Schwarz uses $\sum\chi_\alpha^2=1$ and leaves the off-block cutoff with the synthesized vector. Thus $t\le2$ there, and no Gaussian-moment or chart-count loss enters (8).

The discarded off-block region has a first physical-radius moment. Indeed,
$t_\alpha^2\le CN^3\delta_X^2/r^2$ and the existing weighted physical form imply

$$
\mathcal T_1
:=\sum_\alpha\int r\mathbf1_{t_\alpha\ge1}\chi_\alpha^2|\psi_R|^2
\le CN^3\left[Q_R/R+(C_N+R^{-3})M_0\right].
\tag{9}
$$

Combining this with the actual fast-complement moment $\mathcal W_1$ gives

$$
\boxed{
\|r^{1/2}(\psi_R-T^*\eta)\|
\le\sqrt{\mathcal T_1}+\sqrt{c_1(R)\mathcal W_1}
\le CN^{9/4}\sqrt{\nu(R)}
}
\tag{10}
$$

at $\varepsilon=O(N^{-1})$, $R\gg N^{23/2}$, where $\nu(R)$ is the actual exterior tail. Consequently, at each fixed rank,

$$
\boxed{
\int r|\Psi|^2<\infty
\quad\Longleftrightarrow\quad
\sum_\alpha\int B|\eta_\alpha|^2<\infty.
}
\tag{11}
$$

Neither side of (11) has been proved finite for the general positive eigenstate. It locates the remaining moment problem entirely in the retained slow coefficients.

[Reconstruction proof](../work/block-reconstruction.md).

### Angular operator

Use one common physical input, or its finite Clifford-orbit matrix, and define

$$
L_\alpha=J_\alpha^*U_\alpha\zeta_\alpha[Q_{v_\alpha},\chi_\alpha],
\qquad K=LT^*.
\tag{12}
$$

For $\delta=\psi_R-T^*\eta$, the angular source satisfies exactly

$$
L\psi_R=K\eta+L\delta,
\qquad
\boxed{\|B^{3/2}L\delta\|\le CN^{17/4}\sqrt{\nu(R)}}.
\tag{13}
$$

Thus the angular source can be absorbed into an explicit operator between coefficient spaces, leaving a three-halves-weighted error. The off-block and intrinsic sources already have that weight; the genuine radial source remains on its bounded physical annulus.

The operator $K$ changes slice coordinates and contracts fast variables. It is generally nonlocal and is not automatically symmetric. With $G=TT^*$ and $M=D_{\rm loc}-K$, symmetry in the metric of the minimal physical preimage requires, on appropriate domains,

$$
MG=GM^*,
\qquad
[D_{\rm loc},G]=LAT^*-TAL^*.
\tag{14}
$$

For chart-dependent charge matrices $\Gamma$, $K\Gamma=\Gamma K$ and $\Gamma G=G\Gamma$ are additional nonautomatic conditions. Equation (13) therefore closes the source as an operator identity without yet constructing a self-adjoint global channel Hamiltonian.

[Frame equation and metric condition](../work/block-frame-connection.md).

### Dilation

The exact density-flattened ambient dilation is $A_b+A_t$. The frozen line scales as
$\varphi_{\lambda b}(t)=\lambda^{d_t/4}\varphi_b(\sqrt\lambda t)$, so

$$
[A_b+A_t,P]=\frac32[A_t,P],
\qquad
[A_b-\tfrac12A_t,P]=0.
\tag{15}
$$

Ordinary dilation commutes with every homogeneous scalar root cutoff but moves the Gaussian line. Its off-line norm equals $3\sqrt m$ for a real Gaussian, with $m$ the real off-block color dimension, and does not decay radially. The exact complex-Gaussian variance gives a polynomial upper bound $CN^5$ on root cones.

After retaining the scalar connection in $A_b^{\rm eff}$, the useful intertwining is

$$
T\mathsf A-A_s^{\rm eff}T=B_\perp^*(1-P)\mathcal F.
\tag{16}
$$

It acts only on the discarded fast component. With the off-block gate, a Gaussian shell row is added, and the first term has $\sqrt B$-weighted norm at most $CN^5\sqrt{\mathcal W_1}$. No derivative of the complement is needed. A virial expectation still needs graph control of the reconstructed state; small norm error alone does not transfer an unbounded dilation.

[Exact dilation calculation](../work/block-dilation-frame.md).

## Ordered block Schur form

Fix a fast tube $|t|<h$ and a slow ordered domain with $B>R$ and slicing gap $g\ge B/(16N^{3/2})$. Compactly truncate the selected Gaussian line so that its projection $P_h$ preserves the Friedrichs form domain. For $R\ge C_hN^{19/2}$ the actual tube Hamiltonian satisfies

$$
\boxed{Q_hH_{U,h}Q_h\ge c_hR N^{-9/2}Q_h.}
\tag{17}
$$

The proof averages the sixteen charges after grouping the slow curvature with the quadratic fast remainder. This keeps the positive square of $[b,b]+[t,t]$. The mixed fast/slow anticommutator contains only linear fast position and momentum, is fast-fermion odd, and is controlled by the selected gap. No small internal-diameter/gap ratio is imposed.

Write $A_h=J_h^*D_vJ_h=D_v^s+W_h$ and let $s_\varepsilon$ be the exact Hamiltonian Schur form. For $\varepsilon$ below half the complement gap,

$$
\boxed{
\left|s_\varepsilon[\eta]-
\left(\|A_h\eta\|^2-\varepsilon\|\eta\|^2\right)\right|
\le C_h\left[
\frac{N^{41/2}}{R^3}\|A_h\eta\|^2
+\frac{N^{16}}{R^2}\|\eta\|^2
\right].
}
\tag{18}
$$

This holds on the entire physical slow form domain and retains its internal energy. The normal-column square cancels at leading order in the lower Schur estimate; the diagonal $W_h$ is retained. Comparing with the canonical slow form alone requires the separate sufficient scale $R\gg N^{29/2}$.

For an actual localized state with form-dual source $f$, the reduced equation is exactly
$s_\varepsilon[\xi,\eta]=f[Z_\varepsilon\xi]$, where $Z_\varepsilon$ is the Schur test lift. The source is not zero merely because the original global state is an eigenstate. Only the Hamiltonian complement inverse is proved; no first-order Dirichlet charge inverse is presumed.

[Coercivity, domain, Schur comparison, and source](../work/block-schur.md).

### Common fast band

The averaged frozen Hamiltonian $\overline H_f=16^{-1}\sum_\alpha E_\alpha^2$ has a useful spinor-independent low band. If $\delta_0=cB/N^{9/2}$ is below the selected-charge gap, then
$\lambda_2(\overline H_f)\ge\delta_0/16$. Retain its unique ground line only where $e_0<\delta_0/32$, and set the projection $\overline P$ to zero elsewhere. Then

$$
\|(1-\overline P)u\|^2
\le C_h\left[
\frac{N^{9/2}}R q_H[u]
+\left(\frac{N^{57/2}}{R^3}+\frac{N^{10}}{R^2}\right)\|u\|^2
\right].
\tag{19}
$$

The retained line is even, neutral, smooth on its rank-one region, and has nonzero overlap with the selected line. Its ground energy need not vanish. The rank-zero continuation is not smooth, so (19) is not yet a differentiated channel construction.

An everywhere-simple averaged ground line is false. In an exact $SU(4)$, $3+1$ background with $K_e=gI_3$, take

$$
R_1-iR_2=
g\begin{pmatrix}0&4\sqrt2&0\\0&0&4\sqrt{33}\\0&0&0\end{pmatrix}.
\tag{20}
$$

The full averaged fermion pencil has inertia $(20,8,20)$. Neutral half-filling occupies all 20 negative modes and four of eight zero modes, giving exactly $\binom84=70$ ground states. Its neutral excitation gap tends to zero in the explicit crossing family. This occurs above the low-band cutoff and does not contradict (19).

[Common-band derivation](../work/block-schur.md#common-hamiltonian-band) · [Exact degeneracy](../work/common-fast-ground-degeneracy.md).

## Internal threshold

For a genuine scalar forcing in nine center dimensions,

$$
(-\Delta_c/2+\lambda-\varepsilon)u=f,
$$

radial identities prove

$$
\begin{aligned}
2(\varepsilon-\lambda)\|\sqrt r\,u\|^2
&\le\|r^{3/2}f\|^2,&\lambda&<\varepsilon,\\
24(\lambda-\varepsilon)\|\sqrt r\,u\|^2
&\le\|r^{3/2}f\|^2,&\lambda&>\varepsilon.
\end{aligned}
\tag{21}
$$

The inverse-square-root threshold loss is sharp. Continuity of the internal spectral measure does not make its squared singular integral finite.

This failure persists for the paired slow-charge equation. At $\lambda=\varepsilon$, a smooth exterior tail $u\sim r^{-\alpha}$, $9/2<\alpha\le5$, is in $L^2$ but has no first radius moment. Set
$\eta_0=u$, $\eta_1=D u/\sqrt\varepsilon$, $s_0=0$, and
$s_1=-\Delta u/(2\sqrt\varepsilon)$. Both pair equations hold exactly and $r^{3/2}s_1\in L^2$. Atom-free internal examples concentrate $\lambda-\varepsilon$ at scale $r^{-2}$ and have the same failure on either side of the threshold.

Two sufficient repairs are proved on the closed side $\lambda\ge\varepsilon$. A genuine scalar source satisfies
$\|\sqrt r\,u\|\le\frac15\|r^{5/2}f\|$. A pure central-divergence source $f=\operatorname{div}_c t$ instead satisfies
$\|\sqrt r\,u\|\le2\|r^{3/2}t\|$.
For the actual numerator $Ds_0+\sqrt\varepsilon s_1$, this suggests testing cancellation of $D_{\rm int}s_0+\sqrt\varepsilon s_1$. That cancellation has not been proved.

These examples do not obey every physical root-support condition and are not BFSS eigenstate counterexamples. They show precisely why positivity, center dimension nine, and the paired equation are insufficient by themselves. The actual source is only in the charge-form dual; applying the scalar $L^2$ estimate also needs its own domain argument.

[Threshold proof, example, and repair](../work/threshold-division.md).

## Next direction

The local count beyond the turning region remains the cleanest core target. If it holds, (6) now controls the entire massive spectral subspace. If it fails, the whole-packet theorem and the $L^{-2}$ soft-flow alternative describe what must replace it; the resulting soft positive vectors may be continuum.

For the channel, weighted reconstruction removes the discarded physical regions from the first-moment problem. The angular term is now an explicit cross-chart operator with a controlled residual. A next advance must establish a compatible global operator/domain or exploit the actual correlated source directly. The threshold analysis points to numerator cancellation or internal propagation respecting the root support, rather than continuity of the internal spectrum alone. The common low band is another possible way to remove chart-dependent charge choices, but its boundary and derivatives remain to be controlled.

The local Schur form supplies a genuine complement inverse with internal energy retained. It still leaves localization source, substantial far exterior norm, and conversion into a point-spectrum statement. No scalar-chart exponent improvement alone fills those gaps.

## Record

The full entry was reread during continuation. Nine new work notes and this report contain the deductions; the status and source records are updated with their scope. Only this research unit and temporary files were edited. The authorized forum was checked once: no newer partner report than the previously recorded eighth report was present. No partner-local file or linked derivation was opened. No new external theorem, separate independent proof audit, or numerical spectral test was added.
