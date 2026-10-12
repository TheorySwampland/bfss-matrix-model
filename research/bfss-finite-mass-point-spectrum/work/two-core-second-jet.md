# Quadratic two-core comparison

## Result

Every fixed actual child point sector of an $SU(3)$ eigenstate has a finite first center moment, including when the child point energy equals the parent energy. The proof combines the complete actual eigenstate source in [Eigenstate fast source](eigenstate-fast-source.md) with the physical comparison proved here.

The actual phased fast overlap in the $2+1$ channel has a vanishing first internal derivative at a collapsed child. The actual diagonal charge term has the same cancellation. Comparing the compressed physical connection with the **full internal-dependent scalar frame**, and synthesizing that frame before projecting the child, gives a five-halves weighted geometric source. The scalar frame's first internal derivative need not vanish away from the collapsed configuration; it is removed by an exact identity rather than estimated as a source.

This note strengthens the physical comparison in [Actual two-core overlap](two-core-overlap.md), whose original proof is retained. It uses the same actual common section, positive slice half-density, ordered-chart convention, gates, and smooth spectral-cut frame. All constants are at fixed rank three. This is a new derivation in the sixteenth exploration batch.

Let $F\psi=(\eta_0,\eta_f)$ be that actual frame. After the fixed ordered-block permutations, all its exterior canonical spaces are copies of

$$
\mathcal H_s=\mathcal H_2\widehat\otimes
 L^2(\mathbb R^9_c;\mathcal F_c),
\qquad
D_{s,\alpha}=Q_{2,\alpha}+\Pi_2D_{c,\alpha}.
\tag{1}
$$

Write $x$ for the child coordinate, $u=|x|$, $\rho=|c|$, and $B^2=u^2+\rho^2$. Let $P_\nu$ be one actual child point projection and $J_\nu$ its isometric insertion. The zero eigenspace is the stipulated ground space. For a positive point level, finite multiplicity follows from [Rank-two channel propagation](forest-channel-propagation.md#bounded-energy-point-multiplicity), and all polynomial moments follow from [Rank-two continuum propagation](child-continuum-propagation.md#point-regularity).

For an orthonormal basis $\phi_1,\ldots,\phi_{m_\nu}$ of this child eigenspace, put

$$
A_{4,\nu}^2=\sum_a\int u^4|\phi_a(x)|^2\,dx,
\qquad
K_\nu^2=\sum_a\|\nabla_x\phi_a\|^2.
\tag{2}
$$

Both are finite. At zero energy use the accepted fourth ground moment and the cutoff kinetic argument in [Actual two-core overlap](two-core-overlap.md#internal-regularity-supplied-by-the-child-state). At positive energy the stronger Schwartz conclusion in the continuum note also supplies them. No internal derivative of an arbitrary input coefficient is assumed below.

Define the scalar isometry $\mathsf V$ over (1) from the **full** spectral-cut label vector evaluated at $b(x,c)$, as specified below, and its exact scalar connection $C_{\mathsf V,\alpha}$. If $K_{ff,\alpha}$ is the actual compressed physical connection, then

$$
\boxed{
\begin{aligned}
&\|\mathbf1_{\rho\ge R}\rho^{5/2}
 J_\nu^*\mathsf V^*
 (K_{ff,\alpha}-C_{\mathsf V,\alpha})\xi\|\\
&\quad\le C\left[
 \sqrt{m_\nu}
 +(A_{4,\nu}+K_\nu+\sqrt{m_\nu})R^{-1/2}
 \right]\|\xi\|
 +CR^{-1/2}\|\nabla_c\xi\|,
\end{aligned}}
\tag{3}
$$

for $R\ge R_*$ and $\xi$ in the center $H^1$ domain of the exterior direct integral. Here $R_*$ is a fixed multiple of the frame radius. On a bounded center ball the same row is bounded without the displayed powers of $R$. Thus its global five-halves weighted norm is finite on every actual analyzed form coefficient.

The actual diagonal $W_\alpha=\operatorname{diag}(W_{\beta,\alpha})$ obeys the stronger exterior row estimate

$$
\boxed{
\|\mathbf1_{\rho\ge R}\rho^{5/2}
 J_\nu^*\mathsf V^*W_\alpha\xi\|
\le C A_{4,\nu}R^{-1/2}\|\xi\|.
}
\tag{4}
$$

The conclusion (3) concerns the difference from $C_{\mathsf V,\alpha}$, including its full internal dependence. It does not assert the analogous five-halves estimate for the unsynthesized difference from the collapsed free-center connection. That latter difference contains a first internal derivative of size $u/\rho^2$.

**Actual point-channel theorem.** Fix $E<\infty$ and choose one frame radius $R_0$ above the established exterior scales and $C_3(1+E)$. For every actual child point level $\nu\ge0$ and physical eigenvector

$$
H_3\psi=\varepsilon\psi,
\qquad 0<\varepsilon\le E,
$$

$$
\boxed{
\|\langle\rho\rangle^{1/2}J_{\nu,\oplus}^*F_f\psi\|
 +\|\langle r\rangle^{1/2}\mathcal R_\nu\psi\|
\le C_{\nu,E,R_0}\|\psi\|,
\qquad
\mathcal R_\nu=F_f^*P_\nu^{\oplus}F_f.
}
\tag{4a}
$$

The constant depends on the fixed child eigenspace and its moments, the parent energy bound, and the chosen radius. There is no singular factor at $\nu=\varepsilon$. In particular the theorem covers the resonant point channel omitted from the first overlap note. The same conclusion holds for a finite sum of child point projections. The map $\mathcal R_\nu$ is positive and bounded; it is not asserted to be an orthogonal or spectral projection. The theorem does not assert a moment for the full physical state.

## Full scalar product frame

Use the canonical block coordinate

$$
b_i(x,c)=\operatorname{diag}
 \left(x_i-c_iI_2/\sqrt6,\,2c_i/\sqrt6\right).
\tag{5}
$$

The label space is

$$
\mathscr L=\bigoplus_{e=1}^9\bigoplus_{k=1}^2
 L^2([-1,1],d\tau).
\tag{6}
$$

Let $a(b)\in\mathscr L$ be the complete scalar vector of [Smooth spectral-cut frame](spectral-cut-frame.md), so $\|a(b)\|=1$ for $B>0$. Keep every label, including labels whose cut can split the canonical rank-two block when $u$ is large. At this stage these are scalar functions on the one fixed product (1); no physical identification between distinct cluster groupings is being asserted.

Extend $a(b)$ smoothly through a fixed ball $B\le3R_0$ as a real unit vector. For example, interpolate with a fixed nonnegative unit vector in $\mathscr L$ and normalize. The interpolation has norm bounded away from zero because both vectors are nonnegative. Call the extension $\widetilde a$ and put

$$
(\mathsf Vv)_\beta=\widetilde a_\beta(b)v,
\qquad \mathsf V^*\mathsf V=1,
\qquad T_\alpha=\operatorname{diag}(D_{s,\alpha}).
\tag{7}
$$

There is no derivative in $\tau$. The product charge has the ordinary scalar Clifford symbol, so

$$
L_\alpha=[T_\alpha,\mathsf V],
\qquad
C_{\mathsf V,\alpha}
=L_\alpha\mathsf V^*+\mathsf VL_\alpha^*.
\tag{8}
$$

The bounded-symbol and Parseval identities give

$$
\mathsf V^*L_\alpha=0,
\qquad
\boxed{
\mathsf V^*(T_\alpha-C_{\mathsf V,\alpha})
=D_{s,\alpha}\mathsf V^*.
}
\tag{9}
$$

The identity holds on the ordinary canonical product-charge domain. Multiplication by $\mathsf V$ and synthesis by $\mathsf V^*$ preserve that domain because their charge commutators are bounded. Smoothness, homogeneity, and $\rho\le B$ also give

$$
\|\rho C_{\mathsf V,\alpha}\|\le C,
\qquad
\|\rho K_{ff,\alpha}\|\le C.
\tag{10}
$$

The second estimate is the actual physical bound already established in the first overlap note. The radial extension in (7) changes these statements only by a fixed bounded term.

The map $\mathsf V$ is distinct from the physical pre-extraction scalar map in $F=\mathcal A V_{\rm phys}$. Its use is legitimate because all rank-three exterior **canonical charges** have already been identified with (1). The actual operators $K$ and $G=FF^*$ are still compared by their physical kernels below. In particular, an algebraic identification of canonical charges is not substituted for that comparison.

## Actual frozen phase

Restrict temporarily to a small same-cluster overlap tube $u\le a\rho$, with $a>0$ fixed sufficiently small, and with active axes $e,f$. On this tube both cross-gaps are at least $c_*\rho$, the common-band cutoff is identically one, and every active physical cut preserves the rank-two cluster. These facts follow from the support argument in [Actual two-core overlap](two-core-overlap.md#which-physical-cut-can-overlap): a cut through the internal pair has a spectral gap smaller than the forbidden spectral-cut collar.

Write the off-block coordinate as $z_i\in\mathbb C^2$, with $z_e=0$, and set

$$
\Delta_i=x_i-\sqrt{3/2}\,c_iI_2,
\qquad
\mu_e(b)=|\det_{\mathbb C}\Delta_e|^2.
\tag{11}
$$

The frozen linear reslice and its positive half-density are

$$
(M_{fe}(b)z)_i=z_i-\Delta_i\Delta_f^{-1}z_f,
$$

$$
(\mathsf T_{fe}(b)h)(t)
=\left(\frac{\mu_e(b)}{\mu_f(b)}\right)^{1/2}
 h(M_{fe}(b)t).
\tag{12}
$$

The determinant identity $|\det_{\mathbb R}M_{fe}|=\mu_e/\mu_f$ makes this a unitary map between the two fast coordinate spaces. At the frozen background its fermionic identification is the identity after the already fixed ordered color permutation.

For the existing phased common sections define

$$
\mathcal D_{fe}(b)=\chi_e(b)-\mathsf T_{fe}(b)\chi_f(b),
\qquad
\mathcal O_\rho=1+\rho|t|^2+\rho^{-1}|p_t|^2.
\tag{13}
$$

For every fixed finite oscillator order $m$,

$$
\boxed{
\|\mathcal O_\rho^{m/2}\mathcal D_{fe}(b)\|
\le C_m u^2/\rho^2.
}
\tag{14}
$$

Here is the phase-sensitive proof. If the internal tuple is commuting, diagonalize it by one fixed internal unitary. Let $\lambda_1,\lambda_2\in\mathbb R^9$ be the two signed cross-root vectors, $r_a=|\lambda_a|$, and $n_a=\lambda_a/r_a$. The normalized root-plane section in the $e$ slice is

$$
(r_a/\pi)^4|n_a\cdot e|
 \exp[-r_a|P_{n_a^\perp}t_a|^2/2],\eta(n_a).
\tag{15}
$$

Its linear reslice preserves $P_{n_a^\perp}t_a$ and has real determinant $|\lambda_{a,e}/\lambda_{a,f}|^2$. The positive square root maps the normalized Gaussian in the $f$ slice exactly to (15). The spin vector $\eta(n_a)$ is the same established parallel pair vacuum.

These are the actual phases, not just representatives of the same lines. The homogeneous center path defining the selected section stays commuting in this fixed internal diagonalization. The positive normalized Gaussian and standard parallel pair-spin product have zero Berry form along it and start at the prescribed scalar vacuum. They therefore solve the same projection-transport equation as the selected section. The common projection has the same line on commuting backgrounds, so its normalized projection of the selected section is the section itself. The pair factors are even; their reordering adds no scalar sign. Conjugating back by the fixed internal unitary proves

$$
\mathcal D_{fe}(b)=0
\quad\text{on every internally commuting background.}
\tag{16}
$$

Joint internal degeneracies are included by continuity. No derivative of an internal diagonalizer is taken.

The finite derivatives needed for Taylor's theorem are controlled directly. Rescale to $n=c/\rho$, $y=\sqrt\rho\,t$, and $\xi=x/\rho$. Their parameters range over a compact enlarged tube with uniformly invertible slice matrices. The frozen charges and the quadratic oscillator defining the common band are smooth there; the relevant ground line is simple and has a uniform gap after reducing $a$ if necessary. Resolvent differentiation, the selected-section transport equation, and the normalized common projection give smooth sections to every prescribed finite order, including fixed oscillator moments. Their coordinate representatives and derivatives have a polynomial times a uniform Gaussian envelope in $y$. Homogeneity yields

$$
\|\mathcal O_\rho^{m/2}\partial_b^\ell\chi_e\|
+\|\mathcal O_\rho^{m/2}
 \partial_b^\ell(\mathsf T_{fe}\chi_f)\|
\le C_{m,\ell}\rho^{-\ell}.
\tag{17}
$$

Each line $C+s h_{i,A}$, with only one spatial/color internal coordinate nonzero, is commuting. These coordinate directions span all 27 internal variables. Equations (16)--(17) therefore imply

$$
\mathcal D_{fe}(C)=0,
\qquad D_x\mathcal D_{fe}(C)=0,
\tag{18}
$$

and the integral Taylor remainder proves (14). In particular, this step does not require the actual fast line to be chart invariant on noncommuting tuples.

## Actual diagonal

Keep the exact compressed diagonal

$$
W_\alpha=c_\alpha(A)
 +J^*(\mathcal B_{2,\alpha}+\mathcal C_{3,\alpha})J.
\tag{19}
$$

The accepted commuting cancellation holds for the selected section in every ambient slow direction. It also holds for the common section: at a commuting point the two normalized vectors agree, and the extra derivative of the common projection contributes no Berry component because $P(dP)P=0$.

Consequently $W_\alpha$ vanishes on every internally commuting tuple. The same coordinate-line argument gives $D_xW_\alpha(C)=0$. The smoothness argument in (17) supplies the third section derivatives needed to differentiate the Berry term twice. Since $W_\alpha$ has homogeneity minus one,

$$
\|D_b^jW_\alpha\|\le C_j\rho^{-1-j},
\qquad j\le2,
$$

$$
\boxed{\|W_\alpha(b)\|\le Cu^2/\rho^3
\quad (u\le a\rho).}
\tag{20}
$$

On the rest of an actual first-root chart the existing critical bound is $C/B\le C/\rho$. With constants enlarged at the tube boundary, the diagonal therefore has the capped estimate

$$
\|W_\alpha(b)\|
\le C\rho^{-1}\min\{u^2/\rho^2,1\}.
\tag{21}
$$

Since

$$
\rho^3\min\{u^4/\rho^4,1\}
\le u^4/R\qquad(\rho\ge R),
\tag{22}
$$

Cauchy--Schwarz against the inserted child basis proves (4), including the extra bounded scalar row $\mathsf V^*$. The region of bounded $\rho$ costs only a fixed bounded norm. This estimate uses a child moment, never a moment of $\xi$.

## Rank-two curvature refinement

For the actual $SU(2)$ child, the quadratic bounds have a stronger form which does not require a fixed child projection. Define

$$
\delta_x=\left(\sum_{i<j}\|[x_i,x_j]\|^2\right)^{1/2}.
\tag{22a}
$$

In an orthonormal Pauli basis, the child tuple is a real $9\times3$ matrix. If its singular values are $s_1\ge s_2\ge s_3\ge0$, then

$$
\delta_x^2\asymp
 s_1^2s_2^2+s_1^2s_3^2+s_2^2s_3^2.
\tag{22b}
$$

Let $x_0$ be its rank-one singular-value truncation. It is a commuting tuple, $|x_0|=s_1$, and $|x-x_0|\le\sqrt2s_2$. The segment joining them stays in the same small internal tube. For either the rescaled fast difference $\mathcal D$ or the diagonal $W$, the zero derivative at the origin and its second derivative bound give

$$
\begin{aligned}
\|\mathcal D(x)-\mathcal D(x_0)\|
&\le C\rho^{-2}(|x_0|+|x-x_0|)|x-x_0|,\\
\|W(x)-W(x_0)\|
&\le C\rho^{-3}(|x_0|+|x-x_0|)|x-x_0|.
\end{aligned}
\tag{22c}
$$

Both values at $x_0$ vanish by the exact commuting cancellation. Since $s_2\le s_1$ and $\delta_x\ge c s_1s_2$, it follows that

$$
\boxed{
\|\mathcal O_\rho^{m/2}\mathcal D_{fe}(b)\|
\le C_m\delta_x/\rho^2,
\qquad
\|W_\alpha(b)\|\le C\delta_x/\rho^3
\quad(u\le a\rho).
}
\tag{22d}
$$

This is a linear curvature estimate specific to a rank-two child; it is stronger than the general square-root curvature bound in the earlier remainder-row note.

For an arbitrary coefficient on this tube it implies the unprojected estimate

$$
\boxed{
\|\mathbf1_{u\le a\rho}\rho^{5/2}W_\alpha\eta\|^2
\le C\int\frac{\delta_x^2}{B}|\eta(x,c)|^2\,dx\,dc.
}
\tag{22e}
$$

Here $B\asymp\rho$ on the tube. Thus the existing actual curvature budget supplies this diagonal source without a child moment. The frozen connection-amplitude difference has the same improvement: its factor $\rho^{-1}\mathcal D$ is bounded by $C\delta_x/\rho^3$. This is an amplitude assertion before estimating the actual slow coordinate translation. The projected proof below controls that translation by shifting its internal derivative onto the fixed child state; (22e) alone supplies neither that unprojected derivative estimate nor the far-region comparison between different cluster groupings.

## Connection kernel

The exact coordinate reslice satisfies the previously derived bounds

$$
b'=b+\delta b,
\qquad |\delta b|\le C|t|^2/\rho,
\qquad |D_b\delta b|\le C|t|^2/\rho^2,
\tag{23}
$$

and its fast part differs from (12) by $O(|t|^3/\rho^2)$. Its positive half-density is the frozen one times $1+O(|t|^2/\rho^2)$. The fermionic rotation differs from the identity by $O(|t|/\rho)$. All assertions refer to the exact same-cluster slice map and its canonical residual block covariance.

It is essential now to keep $a(b)$ and $D_sa(b)$ at the full background. Gauge invariance under the relative block $U(1)$ gives

$$
D_ta(b)=0.
$$

Smooth spectral calculus and homogeneity then give

$$
\begin{aligned}
\|a(b+t)-a(b)\|&\le C|t|^2/\rho^2,\\
\|D_ba(b+t)-D_ba(b)\|&\le C|t|^2/\rho^3,\\
\|D_ta(b+t)\|&\le C|t|/\rho^2.
\end{aligned}
\tag{24}
$$

At $t=0$, the slow part of the physical scalar charge symbol is exactly that of $D_s$. The leading connection insertion is thus the complete matrix

$$
(C_{\mathsf V,\alpha})_{\beta\gamma}(b)
=[D_{s,\alpha},a_\beta(b)]a_\gamma(b)
 -a_\beta(b)[D_{s,\alpha},a_\gamma(b)].
\tag{25}
$$

It includes its generally nonzero internal derivative. Its norm is $O(\rho^{-1})$ on the tube.

Use the normalized **actual** frozen $e$ Gaussian at $b$, rather than replacing its parameters by those at $C$. Its squared norm integrates to one. Equations (14), (23), and (24) compare the physical kernel with (25) times this probability kernel. For some fixed polynomial degree $m$, the amplitude remainder has the envelope

$$
\boxed{
\|\mathcal E^K(b,t)\|
\le C\rho^{16}
 \left(\frac{u^2}{\rho^3}+\rho^{-5/2}\right)
 (1+|\sqrt\rho\,t|)^m e^{-c\rho|t|^2}.
}
\tag{26}
$$

The first term is the quadratic frozen overlap times the critical scalar symbol. The second pays for the off-block scalar derivative and the small physical Clifford rotation, each of size $|t|/\rho^2$ before Gaussian averaging. The nonlinear fast-coordinate and half-density corrections are no larger. Fixed fast-gate tails are exponentially small. All label contractions use the square-integrated smooth spectral-cut derivative bounds; there is no count of continuous labels.

The leading kernel acts on $\xi(b')$. Its coordinate error must also be estimated. On an annulus $\rho\asymp L$, the triangular change of variables in the first overlap note moves the internal translation onto the known inserted child row. Here that row includes the scalar factors $a_\beta(b)$, the leading Clifford coefficient, and a normalized Gaussian amplitude. After dividing by a uniform annular Gaussian envelope, these factors have bounded size and first internal derivative at most $C/L$. Thus the same change of variables gives, after fast integration, the connection coordinate bound

$$
CL^{-3}\left[
 (K_\nu+\sqrt{m_\nu}/L)\|\xi\|
 +\|\nabla_c\xi\|
\right].
\tag{27}
$$

More explicitly, at fixed $t$ invert $x'=x+\delta x$ at fixed $c$. The Jacobian and the shift of the inserted row are bounded by $C|t|^2L^{-1}(K_\nu+\sqrt{m_\nu}/L)$, while the remaining translation of the arbitrary input acts only in $c$ and costs $C|t|^2L^{-1}\|\nabla_c\xi\|$. The connection contributes $L^{-1}$ and the Gaussian second moment contributes another $L^{-1}$. Differentiating the bounded row factors gives the already displayed $\sqrt{m_\nu}/L$ term. This is why no unweighted internal gradient of $\xi$ occurs in (27).

Input and output center radii differ by $O(|t|^2/L)$, so the annular estimates have bounded overlap. Multiplication by $\rho^{5/2}$ in (27) costs only $L^{-1/2}$ after the preceding factors.

## Projected row

The quadratic amplitude in (26), with the five-halves output weight, is bounded by

$$
C\rho^{-1/2}
 \left(\sum_a\|u^2\phi_a\|^2\right)^{1/2}
\le C A_{4,\nu}R^{-1/2}
\qquad(\rho\ge R).
\tag{28}
$$

The fast-scale amplitude $\rho^{-5/2}$ becomes a bounded row, of norm at most $C\sqrt{m_\nu}$, after the same weight. Cauchy--Schwarz in the internal and fast variables, the normalized Gaussian envelope, and the uniformly bounded coordinate Jacobian prove these bounds on arbitrary $L^2$ input. Extra scalar factors from $J_\nu^*\mathsf V^*$ have norm at most one and the derivative budget used in (27).

For the complementary output region $u\ge a\rho$, no same-cluster coordinate estimate is used. The inserted row satisfies

$$
\|\mathbf1_{\rho\ge R}\rho^{3/2}
 J_\nu^*\mathsf V^*\mathbf1_{u\ge a\rho}\|
\le C_a A_{4,\nu}R^{-1/2}.
\tag{29}
$$

Indeed $\rho^3\mathbf1_{u\ge a\rho}\le a^{-4}u^4/R$. Since $\mathsf V$ commutes with $\rho$ and the output cutoff, factor the far connection row as

$$
\begin{aligned}
&\rho^{5/2}J_\nu^*\mathsf V^*
 \mathbf1_{u\ge a\rho}(K_{ff,\alpha}-C_{\mathsf V,\alpha})\\
&\quad=
\bigl(\rho^{3/2}J_\nu^*\mathsf V^*
 \mathbf1_{u\ge a\rho}\bigr)
\bigl(\rho(K_{ff,\alpha}-C_{\mathsf V,\alpha})\bigr).
\end{aligned}
\tag{30}
$$

The second factor is bounded by (10). All nonmatching physical root groupings are allowed here. Neither their preservation of an internal tail nor a small internal shift is required.

Combining (26)--(30) proves (3). In particular, scalar full-frame synthesis is compatible with the near/far argument: the near region uses only its genuinely active same-cluster labels, while every artificial or physically different grouping in the complementary region is paid for beside the fixed output child state.

## Unprojected near-tube row

The actual product form supplies precisely the weighted internal derivative required by the coordinate translation. This gives a further result on the near tube without a child point projection.

Let $q_s$ be the canonical form of (1), summed or integrated over labels when appropriate. Write its ambient expression as

$$
q_s[\zeta]=\tfrac12\|\nabla_{x,c}\zeta\|^2
 +\langle\zeta,(V_2(x)+\mathcal Y_2(x))\zeta\rangle,
\qquad
V_2\asymp\delta_x^2\ge0,
\qquad \|\mathcal Y_2(x)\|\le Cu.
\tag{30a}
$$

Initially use a compact physical smooth vector and put $w=(1+B^2)^{-1/4}$. The product charge rule gives

$$
q_s[w\zeta]\le C(q_s[\zeta]+\|\zeta\|^2).
\tag{30b}
$$

Indeed $w$ and its first derivatives are bounded and $D_sw=wD_s+[D_s,w]$, with bounded Clifford commutator. Since $w^2u\le1$, the negative Yukawa contribution in (30a) is at most $C\|\zeta\|^2$. The positive kinetic and quartic terms therefore give

$$
\boxed{
\|\langle B\rangle^{-1/2}\nabla_{x,c}\zeta\|^2
 +\|\langle B\rangle^{-1/2}\delta_x\zeta\|^2
\le C(q_s[\zeta]+\|\zeta\|^2).
}
\tag{30c}
$$

For the first term, subtract the bounded derivative term $(\nabla w)\zeta$ from $\nabla(w\zeta)$. Compact radial cutoff and physical form closure prove (30c) for every $\zeta\in D(q_s)$. On each cutoff ball the Yukawa multiplier is bounded, so no global unweighted kinetic domain is used. The constants are uniform under the label integral.

Choose a sufficiently small fixed $a$. For $R\ge R_*$ let $\Theta_{\rm out}$ be a smooth output cutoff supported in $\rho\ge R$, $u\le a\rho$. Choose an input cutoff $\Theta_{\rm in}$ equal to one on $\rho\ge R/2$, $u\le2a\rho$, and supported in a slightly enlarged tube, with derivative bounded by $C/\rho$ on its transition. The tube and $R_*$ can be fixed so that the exact same-cluster maps with both fast gates active send every output point in $\operatorname{supp}\Theta_{\rm out}$ into the region where $\Theta_{\rm in}=1$. This follows from $|\delta b|\le C|t|^2/\rho$, $|t|\le2$. Thus the exterior row only sees $\Theta_{\rm in}\xi$. All root cuts in this enlarged tube preserve the same cluster. Fixed core couplings have no output there.

The curvature refinement (22d) replaces the first amplitude in (26) by $\delta_x/\rho^3$. Its weighted output size is $\delta_x/\sqrt\rho$. The input and output child curvatures obey

$$
|\delta_x-\delta_{x'}|
\le C(|x|+|x'|)|x-x'|
\le C|t|^2+C|t|^4/\rho^2
\tag{30d}
$$

on the enlarged tube. The Gaussian moments and coordinate Jacobian consequently bound this amplitude by the input norm $\|\langle B\rangle^{-1/2}\delta_x\Theta_{\rm in}\xi\|$ plus $C\|\Theta_{\rm in}\xi\|$. The fast-scale amplitude $\rho^{-5/2}$ already gives the latter unweighted norm.

For the coordinate term there is now no projection. On $\rho\asymp L$, apply the fundamental theorem of calculus directly to the full slow argument $b'=b+\delta b$. Bounded Jacobians, the critical scalar coefficient $L^{-1}$, and the Gaussian average of $|\delta b|$ of size $L^{-2}$ give

$$
\|\text{connection coordinate remainder}\|_{\rho\asymp L}
\le CL^{-3}\|\nabla_{x,c}(\Theta_{\rm in}\xi)\|_{\text{enlarged annulus}}
 +CL^{-3}\|\Theta_{\rm in}\xi\|_{\text{enlarged annulus}}.
\tag{30e}
$$

The last term also pays the half-density change. With the five-halves output weight, its derivative coefficient is exactly $L^{-1/2}$. Since $B\asymp\rho$ on the input enlargement, dyadic summation and (30c) control it on the ordinary product form domain.

It follows that the actual unprojected comparison obeys

$$
\boxed{
\begin{aligned}
&\|\Theta_{\rm out}\rho^{5/2}
 (K_{ff,\alpha}-C_{\mathsf V,\alpha})\xi\|\\
&\quad\le C\left[
 \|\Theta_{\rm in}\xi\|
 +\|\langle B\rangle^{-1/2}\delta_x\Theta_{\rm in}\xi\|
 +\|\langle B\rangle^{-1/2}
       \nabla_{x,c}(\Theta_{\rm in}\xi)\|
 \right]\\
&\quad\le C(q_s[\xi]+\|\xi\|^2)^{1/2}.
\end{aligned}}
\tag{30f}
$$

The product charge rule for $\Theta_{\rm in}$ justifies the last line. The same reasoning and (22e) give

$$
\|\Theta_{\rm out}\rho^{5/2}W_\alpha\xi\|
\le C(q_s[\xi]+\|\xi\|^2)^{1/2}.
\tag{30g}
$$

These are genuine physical near-tube rows on all actual analyzed form coefficients. They require neither a child point projection nor an unweighted internal gradient. The far output $u\gtrsim\rho$ still allows different physical cluster groupings and is excluded from (30f)--(30g). In particular, the cutoff is a localization of the established row estimate, not a new charge equation for a sharply localized product coefficient; its charge commutator has not been discarded.

## Synthesis before projection

Place a physical eigenvector in its actual finite charge multiplet. Fix a charge and diagonalize its right Hermitian involution; on one resulting component write $q=\pm\sqrt\varepsilon$. All maps below act on the physical variable and commute with that right action. The actual charge equation is

$$
(T_\alpha-K_{ff,\alpha})\eta_f
=q\eta_f+e_{f,\alpha}
 +K_{f0,\alpha}\eta_0.
\tag{31}
$$

The analyzed coefficient belongs to the ordinary canonical form domain, so $\nabla_c\eta_f\in L^2$. The core-to-exterior row has compact center output, as proved in the first overlap note. Define

$$
v_\nu=J_\nu^*\mathsf V^*\eta_f,
\qquad
D_{\nu,\alpha}=J_\nu^*D_{s,\alpha}J_\nu,
\qquad D_{\nu,\alpha}^2=-\tfrac12\Delta_c+\nu.
\tag{32}
$$

Use (9) before the point projection. Since $P_\nu$ commutes with the child charges and parity, the exact equation is

$$
(D_{\nu,\alpha}-q)v_\nu=f_{\nu,\alpha},
\tag{33}
$$

$$
\begin{aligned}
f_{\nu,\alpha}={}&J_\nu^*\mathsf V^*e_{f,\alpha}\\
&+J_\nu^*\mathsf V^*
 (K_{ff,\alpha}-C_{\mathsf V,\alpha})\eta_f
 +J_\nu^*\mathsf V^*K_{f0,\alpha}\eta_0.
\end{aligned}
\tag{34}
$$

The last two terms have the five-halves center weight by (3) and compact core support. The complete physical source is now supplied by equations (2) and (42)--(43) of [Eigenstate fast source](eigenstate-fast-source.md). That theorem retains the exact diagonal on the left and proves

$$
e_{f,\alpha}=s_{f,\alpha}-\widetilde W_{f,\alpha}\eta_f,
\qquad
\|\mathsf B^{5/2}s_\alpha\|_{\rm rms}
\le C_{E,R_0}\|\Psi\|.
\tag{34a}
$$

Here $\Psi$ is the actual charge multiplet and $\widetilde W$ is its bounded collared diagonal, equal to the exact $W$ on the analyzed coefficient. The one chosen radius $R_0$ dominates all $\varepsilon\le E$. The source includes the original partition, fast and common-band gates, normal section and remainder feedback, and the geometric discarded-vector term. No original source is omitted when using (34a).

Scalar synthesis and child projection are contractions for every center weight, and $\rho\le B$. Thus the $s$ term in (34a) has the required projected weight. Equation (4) controls its exact diagonal term. The all-form extraction bounds control $\eta_f$ and $\nabla_c\eta_f$ uniformly on this parent energy interval. Consequently

$$
\boxed{
\|\langle\rho\rangle^{5/2}
 J_\nu^*\mathsf V^*e_{f,\alpha}\|
 +\|\langle\rho\rangle^{5/2}f_{\nu,\alpha}\|
\le C_{\nu,E,R_0}\|\Psi\|.
}
\tag{35}
$$

The threshold-uniform theorem in [Uniform division through an internal threshold](threshold-uniform-charge.md) applied to the actual $L^2$ solution (33) gives

$$
\boxed{
\|\langle\rho\rangle^{1/2}v_\nu\|
\le C(1+|q|)
 \|\langle\rho\rangle^{5/2}f_{\nu,\alpha}\|.
}
\tag{36}
$$

There is no exception at $\nu=q^2$. The extra source power comes from the actual eigenstate complement theorem in (34a), together with the physical geometric and diagonal rows proved here. It is not inferred from the earlier three-halves bound. Summing the right-charge components preserves the estimate. The standard finite Clifford multiplet generated by one physical eigenvector has norm bounded by a fixed multiple of that vector's norm, so the result applies to the original Hamiltonian eigenvector as well.

## Coefficient recovery

The synthesis in (32) loses no uncontrolled projected coefficient. Let $I_\nu$ be the collapsed center scalar frame in the first overlap note, and put $w_\nu=J_{\nu,\oplus}^*\eta_f$. That note already proves on every actual analyzed form coefficient

$$
\rho^{1/2}(1-I_\nu I_\nu^*)w_\nu\in L^2.
\tag{37}
$$

It uses the known physical reconstruction defect, the actual Gram kernel, and the finite first child moment; it does not use propagation or a moment of $\eta_f$.

The smooth spectral-cut Taylor bound gives

$$
\|a(b)-a(C)\|_{\mathscr L}
\le C\min\{u^2/\rho^2,1\}.
\tag{38}
$$

Inserting the fixed child state and using (2) therefore yields

$$
\|\mathbf1_{\rho\ge R}\rho^{1/2}
 (J_\nu^*\mathsf V^*-I_\nu^*J_{\nu,\oplus}^*)\xi\|
\le C A_{4,\nu}R^{-3/2}\|\xi\|.
\tag{39}
$$

The modifications of both scalar frames on bounded center balls give only bounded weighted rows there. Consequently $v_\nu-I_\nu^*w_\nu$ has a first center moment. Combining this with (35)--(37) proves

$$
\rho^{1/2}J_{\nu,\oplus}^*\eta_f\in L^2
\quad\text{also when }\nu=q^2.
\tag{40}
$$

For physical reconstruction use $B\le\rho+u$ and the finite first child moment:

$$
\|B^{1/2}J_{\nu,\oplus}w_\nu\|^2
\le\|\rho^{1/2}w_\nu\|^2
 +\left(\sum_a\int u|\phi_a|^2\right)\|w_\nu\|^2.
\tag{40a}
$$

The fixed fast gate satisfies $r^2=B^2+|t|^2$, $|t|\le2$, and the established weighted synthesis estimate transfers (40a) to the physical component $F_f^*P_\nu^{\oplus}F_f\psi$. All constants in this argument are uniform for $0<\varepsilon\le E$ at the one selected radius. This proves (4a). A finite child point sum is treated by taking the corresponding finite basis in (2), or by adding the finitely many estimates. This reconstruction remains a positive bounded operator, not a spectral projection.

## Scope

The zero first internal derivative of the frozen overlap and diagonal, the actual five-halves geometric row (3), and the exact full scalar synthesis are proved here. Together with the complete source theorem (34a), they establish the actual $SU(3)$ point-channel result (4a) at every fixed child point level, including a resonant level. The unprojected near-tube comparison (30f)--(30g) is a separate physical form-domain result and does not remove the far-grouping region.

The argument treats one fixed actual child point eigenspace, with constants depending on its moments. It neither sums these constants over the full point spectrum nor controls the internally continuous child component. It makes no statement about arbitrary higher-rank cross-tree geometry, full $SU(3)$ first moments, or finite-mass accumulation in the large-rank problem.
