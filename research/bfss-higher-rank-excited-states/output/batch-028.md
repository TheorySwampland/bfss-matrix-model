# Twenty-eighth exploration batch

Date: 2026-10-14. The root [ENTRY](../ENTRY.md) was read in full on continuing the active exploration. The objective remains to determine whether positive point spectrum is unbounded at every fixed rank $N\ge3$. **The assertion remains unresolved.** This batch extends the complete contact cancellation beyond equal spacing, computes actual couplings that break the collinear short-sector protection, treats normalized angular data, and connects the core quasimodes to a precisely normalized stationary matching problem. The deductions await independent review.

## Generic contact cancellation

The [generic contact theorem](../work/generic-dark-contact-coefficient.md) proves

$$
\mathcal R_PJ_\eta=0
$$

for every regular short spacing $a,b>0$ and every trace-zero, zero-angular-momentum initial velocity with nonzero physical bend. All $256$ decorated fast source coefficients and the complete Cartan module are retained. Axial motion and aspect drift are allowed. The actual zero-angular trajectory at unequal spacing has common-axis velocity

$$
\dot e=\frac{(b-a)\nu}{2(a^2+ab+b^2)}\eta,
$$

which must not be omitted from the coefficient calculation.

The full-charge Ward identity and all-bend derivative kernel again remove the spatial Moyal obstruction. Scaling all initial velocities together by $\tau$ yields $\mathcal R_P(\tau)J_\eta=\tau A+N$, where $A$ is Cartan-free and fast-even, while $N$ is fast-odd with one Cartan generator. The actual first and second spatial jets on the source kill force-induced inverse powers of $\tau$. Clifford closure makes $N=0$ and $A$ scalar.

A new exact unitary symmetry sets that scalar to zero. Matrix transpose combined with reflection perpendicular to the trajectory plane fixes the slow ray and commutes with the physical Hamiltonian. It exchanges the two triangle orientations with their correct graded factor order and satisfies

$$
\mathcal T_TJ_\eta=-J_\eta\mathcal T_P.
$$

Thus $\mathcal R_PJ_\eta$ must anticommute with $\mathcal T_P$, which a nonzero scalar cannot do. This argument uses a complex-linear unitary; an antiunitary relation would not suffice.

The selected direct calculation agrees. On the specified unnormalized source $\psi_\chi=\sqrt{2\lambda}J_\eta\chi$, the raw divided bosonic derivative is $-\nu\mathcal D_\eta/(4a^2b^2)$, while the complete canonical second-order coefficient is $i\nu\mathcal D_\eta/(4a^2b^2)$. Its bosonic and fermionic pieces contain axis-rotation terms that cancel only after both are included. The result extends the scalar-ray cancellation, not the normalized packet theorem or an all-orders selection rule.

## Next passage coefficient

The [next-contact calculation](../work/next-dark-passage-coefficient.md) identifies the finite-evolution term after the complete contact cancellation. With the exact divided dressing applied to all outgoing dark columns, write the generator as $\Lambda+hA+h^2E+O(h^3)$ and the source as $J+h\eta$, where $A(0)=0$ and $A(t)J=0$. For a target with quadratic gap $\kappa t^2+O(t^3)$ and $E_{PT}(0)J=0$, the passage on $[-h^{1/4},h^{1/4}]$ is

$$
h^{5/3}3^{1/6}\Gamma(2/3)\operatorname{sgn}(\kappa)|\kappa|^{-2/3}
\left.\partial_t(E_{PT}J+A_{PT}\eta)\right|_{t=0}
+O(h^{7/4}).
$$

The theorem retains the finite-window endpoint term and bounds source-block mixing by the same remainder. Its coefficient is unchanged by an order-$h$ change of source frame only when the induced change of $\eta$ is included.

For the symmetric BFSS ray, the note reduces the canonical slope to the actual fourth transported vertex jet, the derivative of the complete second-order block, and specified internal-generator jets. That matrix has not yet been evaluated. A further one-orientation Cartan-linear second-order tensor is now explicit, including its component perpendicular to the first splitting image; its reversed-orientation and spectator conventions remain to be assembled into the full sum. The old unitary symmetry permits a nonscalar slope and does not force its cancellation. Conversely, surjectivity of the first bright merging derivative allows a different order-$h$ physical source preparation to cancel any computed slope. A nonzero slope for one preparation would therefore not yield a uniform lower bound over all such corrected sources. This is a finite-evolution statement, with no matrix-PDE or radiation conclusion.

## Breaking the short sector

The [higher-coupling calculation](../work/short-sector-higher-coupling.md) goes beyond the previously protected $294$-dimensional collinear short factor. At equal unit spacing and zero slow momentum, its complete selected canonical $H_2$ merger is

$$
F_{12}^\dagger(u)F_{23}^\dagger(v)
\longmapsto
F_{13}^\dagger(v)\eta_{12,-}(u)
+F_{13}^\dagger(u)\eta_{23,-}(v)
-\frac{u^tv}{4}F_{13}^\dagger\cdot\eta_{13,-}.
$$

The Cartan operator is in the opposite collinear chirality, outside the four-family contraction constraints defining the old protection. The coefficient comes from the Gauss-spin square. The required Yukawa–Yukawa virtual term vanishes by its four-external-field chirality support; the other direct terms cannot supply the selected fermion content.

For a normalized null spinor $v=(s_1+is_2)/\sqrt2$, the protected tensor $v^{\otimes4}$ with a long bosonic spectator has a normalized long-pair matrix element of magnitude $\sqrt2$. On the full relevant factor the selected map is Clifford contraction

$$
D:\operatorname{Sym}^4_0(S)\otimes\mathbb C^{16}
\longrightarrow\operatorname{Sym}^3_0(S)\otimes\mathbb C^{16},
$$

with rank $1344$, kernel dimension $3360$ and nonzero squared singular value $7/2$. This one coefficient therefore breaks the entire invariant-sector claim but retains a substantial kernel.

The actual first noncollinear internal derivative supplies a complementary observation. It changes the Cartan chirality; a fixed-slice calculation must retain its Gauss-spin contribution. For an explicit protected witness its squared norm is $a^{-3}+b^{-3}$. Summing that derivative followed by merging over eight internal bend directions and eight observation directions gives the exact Gram

$$
\sum_{u,w}(K_w^*Y'_{T,u})^*(K_w^*Y'_{T,u})
=12I+4D^*D,
$$

with eigenvalues $12,26$. Thus this finite coefficient family has no kernel on the old $294$ factor with arbitrary Cartan entanglement. One fixed internal bend still leaves an explicit $1386$-dimensional harmonic rank-six kernel. These are coefficient and finite-word results; neither the nonzero $H_2$ entry nor the aggregate Gram is an integrated passage amplitude.

## Full angular preparation

The [full angular projection calculation](../work/full-angular-projected-packet.md) treats the explicit invariant-coefficient dark seed as an actual physical vector. In mass-normalized Jacobi coordinates take

$$
x_*=a\otimes e,\qquad \xi_*=b\otimes u,
\qquad e\perp u,\quad a\cdot b=0,
\quad R_0=|a|>0,\quad K_0=|b|>0.
$$

Its exact Spin(7) phase-point invariance restricts its full Spin(9) content to integral labels $\lambda=(n,m,0,0)$. Every positive-third-row projection is exactly zero. For each fixed allowed label, $\dim V_\lambda^{\mathrm{Spin}(7)}=n-m+1$.

At generic unequal collinearity, excluding the extra discrete color-permutation stabilizer at equal spacing, the normalized seed satisfies

$$
\|P_\lambda f_h\|^2
\sim d_\lambda(n-m+1)
\frac{322560}{\sqrt\pi R_0^7K_0^7\sqrt{R_0^2+K_0^2}}h^{15/2}.
$$

The coherent overlap phase vanishes identically because $a\cdot b=0$. Gaussian integration over the fifteen-dimensional two-frame orbit gives the constant. This proves nonvanishing of the full singlet projection and fixes its normalization cost $h^{-15/4}$. It supplies neither normalized evolution nor access to high-third-row sectors; those need different stabilizer coefficients.

The [fixed-type shape operator](../work/fixed-type-shape-crossing.md) supplies the general geometric framework. For body coordinates $q=Re_1$, $y=Ce_1+Be_2$,

$$
ds_{\rm sh}^2=dR^2+dC^2+dB^2
-\frac{(C\,dB-B\,dC)^2}{R^2+C^2+B^2},
\qquad d\mu=R^8B^7\,dR\,dC\,dB.
$$

The fixed-type body fiber is $\operatorname{Hom}_{\mathrm{Spin}(7)}(V_\lambda,\mathcal F)$, retaining the fast and Cartan action. Its singular normal operator contains the compensated Spin(8) Casimir, not just the ordinary orbital label. In unit normal radius $\rho$, spherical degree $l$ gives

$$
-\frac{h^2}{2}\left(\partial_\rho^2+\frac7\rho\partial_\rho
-\frac{l(l+6)}{\rho^2}\right).
$$

The inherited regular behavior is $\rho^l g(\rho^2)$; the other local solution is not square integrable. There is no free radial endpoint parameter. In particular, the invariant vector-valued packet is an orbital $l=1$ channel with flattened centrifugal coefficient $63/4$.

## Normalized radial passage

The [radial crossing calculation](../work/angular-radial-crossing-dynamics.md) proves a direct normalized passage law for the specified quadratic normal model, retaining the complete actual collinear internal Yukawa matrix. Its input is the normalized coherent Spin(8) average, an exact Bessel vector harmonic whose momentum distribution is a width-$\sqrt h$ shell. This avoids dividing the old error by a vanishing projection norm.

The scalar radial dynamics preserves both annihilators $L_qF_h=L_pF_h=0$. Internal Yukawa transport breaks that instantaneous darkness. Its double-pair output decomposes into orbital degrees zero and two, with squared norm ratio $1:7$. The centrifugal term stays in the exact reference, including the focal core at radius $O(h)$.

On $[-h^{5/16},h^{5/16}]$, with a specified annular inverse-gap unitary at both endpoints, the model has a nonzero double-short-pair amplitude of order $h^{7/6}$ with norm error $O(h^{19/16})$. Its probability is

$$
\frac{\chi b_Y^2}{2}\,3^{1/3}\Gamma(2/3)^2
(\alpha\nu^2)^{-4/3}h^{7/3}+O(h^{113/48}),
$$

where $\alpha=\chi(a+b)/(2ab)$ and $b_Y^2=4\lambda(a/b+b/a+1)/(a+b)$. At unit spacing $\chi=\alpha=3/2$ and $b_Y^2=24$. Relative dilation changes the leading coefficient and is retained, as are the larger endpoint terms.

This is still a radial-model theorem. Tangential aspect fluctuations can contribute at the same $h^{7/6}$ order, and the actual shape metric, coefficient variation and higher principal potential terms require a comparison preserving the annihilator structure. The double-short-pair occupation also confines all centers; its conversion is not an established radiation mechanism.

## Core matching consequence

The [core quasimode matching analysis](../work/core-quasimode-matching.md) refines the actual fixed-type construction to compactly supported vectors with scaled residual $\delta_h=o(h)$. The exact source decomposition is

$$
u=\Psi_e^+Ju+R_0^+(e)P_0(P-e)u.
$$

Off an interior Dirichlet pole, a compact core vector has zero boundary-chart coordinate. It therefore forces reference amplification at least $\delta_h^{-1}=\omega(h^{-1})$, rather than a nonzero approximate matching vector in that chart.

A controlled change of chart gives a positive conclusion. Retain all interior Dirichlet modes in a fixed scaled window $[1-w,1+w]$ and use the boundary norm defined by minimal global physical-energy extensions. The normalized boundary operator is identity plus compact, so an exact finite Schur reduction can be chosen with controlled row norm. The resulting finite matching matrix satisfies

$$
s_{\min}(M_h^{[w]})
\le\frac{2\delta_h(2+\sqrt{2+w}/w)}
{\sqrt{1-\delta_h^2/w^2}}=o(h).
$$

Its core reconstruction differs from the original quasimode by $O_w(\delta_h)$. The retained dimension may grow; no conditioning bound for conversion back to a prescribed unaugmented chart is inferred.

For $M=A-iT^*T$ and a normalized approximate null vector with residual $\varepsilon$, one has $\|Tx\|\le\sqrt\varepsilon$ and $\|Ax\|\le\varepsilon+\|T\|\sqrt\varepsilon$. Projection onto the exact Hermitian kernel also requires its nonzero spectral gap. Even with bounded $T$, these approximate statements do not force a crossing: an exact nonnegative core–lead differential model has $\det A(E)\ne0$ throughout its open continuum while admitting quasimodes, small matching singular values and an outgoing pole approaching the real axis. The actual BFSS quasimodes have not been turned into exact eigenstates or resonances.

## Record and continuation

The new full-angular Gaussian constant and fifteen-dimensional Gram determinant passed a targeted symbolic check. Fourteen changed Markdown artifacts passed checks of local links and anchors, equation tags, display delimiters, whitespace, control characters and final newlines. These source checks and targeted integration of the coefficient, shape and matching conventions do not replace independent mathematical review. Earlier unchanged vertex, aspect and orbit certificates were not rerun. Research writes remain inside this unit and temporary locations; concurrent partner work was excluded.

The generic contact cancellation removes unequal spacing alone as a way to recover that candidate ray coefficient. The later passage calculation must retain the complete source and endpoint convention. A normalized actual angular packet law needs the tangential and shape terms at its first surviving order. The newly exposed short-sector couplings still need coherent passage, and the augmented stationary singular value still needs an exact joint-kernel argument or a genuine absence estimate. The original assertion remains unresolved, and the exploration goal remains active.
