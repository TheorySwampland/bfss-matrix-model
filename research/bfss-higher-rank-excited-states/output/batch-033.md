# Thirty-third exploration batch

Date: 2026-10-14. The root [ENTRY](../ENTRY.md) was read in full on continuing the active exploration. The preceding batch made concrete progress. The objective remains to determine whether positive point spectrum is unbounded at every fixed rank $N\ge3$. **The assertion remains unresolved.** The new deductions below await independent review.

## Quantitative core state

The [polynomial-time core construction](../work/polynomial-time-core-quasimode.md) improves the previous diagonal $o(h)$ residual. In the fixed ordinary type $(6,6,6,0)$ and negative canonical conjugation sign, for every fixed $0<\epsilon<1/8$ there are normalized compactly supported actual physical vectors with

$$
\|(P_h-1)u_h\|\le C_\epsilon h^{1+\epsilon},
\qquad
P_h=-\frac{h^2}{2}\Delta+V_4+hV_F,
$$

along a sequence $h\downarrow0$. All ambient bosonic modes and the actual fermion term are retained.

The complete principal-orbit linear flow has norm $O(1+|t|)$, including the longitudinal blocks before Gauss restriction. In the moving quadratic frame, quartic bosonic and linear fermionic potentials leave exactly a cubic/linear interaction of order $\sqrt h$ and a quartic interaction of order $h$. A finite Hermite recurrence gives expansion parameter $\sqrt h(1+T)^4$. Arbitrarily high finite order therefore controls $T=h^{-\epsilon}$ when $\epsilon<1/8$.

The exact signed angular-and-gauge projection has squared norm asymptotic to $c h^{13}$ at the chosen turning point. This loss is explicitly compensated by the expansion order. The proof uses the nonzero stabilizer intertwiner already constructed in this unit, rather than projecting a generic packet with an unknown norm. Time averaging and Plancherel selection choose a nearby nonvanishing spectral center; the exact BFSS dilation then sets its scaled energy to one. A compact physical cutoff costs a smaller error.

For example, $\epsilon=1/16$ gives $O(h^{17/16})$. In original units the residual is only $O(E^{13/64})$, not a vanishing absolute error. The result excludes stationary mass estimates on unrestricted test vectors whose residual loss is $o(h^{-1-\epsilon})$. It does not exclude an estimate confined to the exact matching kernel or prove an eigenstate.

## Exact radiation-free core coordinate

The [conormal-adapted matching construction](../work/conormal-adapted-core-matching.md) removes a projection obstruction for these particular core vectors. Fix the interior spectral window $Z$, its operator $D$, and one physical trace Riesz map $R_\beta$. Enlarge the finite boundary space to contain the complete finite range

$$
GZ,\qquad G=R_\beta^{-1}C_Z^*.
$$

The exact high-boundary elimination then gives, throughout one fixed neighboring-energy chart,

$$
M(e)=\begin{pmatrix}M_b(e)&G\\G^*&D-e\end{pmatrix},
\qquad T(e)=(T_b(e),0).
$$

Thus $T(e)(0,a)=0$ exactly for every retained interior vector $a$. Its physical reconstruction is $a$ extended by zero, and its complete matching defect has norm

$$
\|M(e)(0,a)\|^2
=\|C_Z^*a\|_{\beta^*}^2+\|(D-e)a\|^2.
$$

The zero extension is in the physical form domain; its nonzero interface conormal can prevent membership in the operator domain. Exact zero radiation therefore does not remove the matching equation.

Combining the new core rate with the previous smooth interior filter at width $w_h=h^{1+\epsilon/2}$ gives unit vectors in this adapted chart with

$$
T_h(e)x_h=0,
\qquad \|A_h(1)x_h\|=O(h^{1+\epsilon}),
\qquad \|C_{Z_h}^*a_h\|_{\beta_h^*}=O(h^\infty).
$$

This improves superalgebraically small radiation to exactly zero radiation without a lower bound on the positive radiation singular value. It does so by changing the finite boundary space; it makes no corresponding assertion about a prescribed earlier chart.

The note also proves a dimension-independent comparison of the physical trace norm with its unconstrained version and an exact retention of a minimal raw radiation right inverse through the finite Schur reduction. The remaining raw conditioning is an explicit Gram matrix of actual scattering conormals against an inverse elliptic boundary operator at negative energy.

A conditional crossing test now separates the missing inputs. For a normalized core vector with Rayleigh value $\lambda$, variance $d$, and conormal norm $\tau$, write $\eta^2=d^2+\tau^2$. If the actual constrained conservative complement has gap $g$ on the required interval, a constrained zero lies within $\eta^2/g$ of $\lambda$. A further quantitative inequality involving the physical response, positive radiation singular value and actual matrix norm makes this crossing unique. Even then, the boundary residual transverse to the radiation-free space must vanish exactly to give an eigenvalue. None of these high-energy gap bounds or transverse zeros has been established.

## Complete higher-pair coefficient

The [complete equilateral transfer](../work/complete-equilateral-transfer.md) computes the missing fermionic input to the two-transfer row. The previous nonzero overlap with one bosonic input did not determine the full coefficient on the actual source.

Each neutral short-root pair has three Spin(7) vector copies: the two mixed bosonic vectors $a_i,b_i$ and a normalized fermionic vector $\chi_i$. The complete rows into the two mixed long-root vectors are

$$
\frac1{s^2}
\begin{pmatrix}
-3/2&1/2&\epsilon_i\sqrt6/2\\
1/2&-3/2&\epsilon_i\sqrt6/2
\end{pmatrix},
\qquad \epsilon_{12}=1,\quad\epsilon_{23}=-1.
$$

The additional columns come from two three-root Yukawa vertices, with the opposite signs fixed by the intermediate fermion projectors. Degree, root support and parity exclude the other selected contributions.

With the existing unit bosonic input $d$, introduce the orthogonal unit input

$$
e=\frac{(a_{12}-b_{12})\chi_{23}
-\chi_{12}(a_{23}-b_{23})}{2}\otimes c_4.
$$

The complete selected two-step row is

$$
\frac8{s^4}\langle d+\sqrt3e,\,\cdot\,\rangle.
$$

A new exact exterior-algebra contraction gives $\langle e,A\beta\rangle=0$ and $\langle e,B\beta\rangle=-9a^{-5/2}/2$ on the actual contact output $\beta(a)$. Actual bent internal transport consequently gives

$$
\langle d+\sqrt3e,U_v\beta(a)\rangle
=\frac{9i\sqrt3(\sqrt6-2)}{2a^{3/2}v}+O(v^{-3}).
$$

The complete row is nonzero already at order $v^{-1}$; the earlier bosonic contribution began at $v^{-3}$.

The two gap surfaces cross transversely along the symmetric ray. Summing both minimal time orders produces two Fresnel integrals and the leading local prepared-model output

$$
-\frac{8i\pi h^3}{\alpha s_*^4}
\langle d+\sqrt3e,\psi\rangle
\exp\left[-\frac{i((3A-\sqrt3Z)^2+X^2)}\alpha\right]g.
$$

Here $\sqrt h(A,X,Z)$ are shape offsets, $\alpha=-\sqrt3v+O(v^{-1})$ is the actual crossing slope, and $g$ is the incoming envelope. The transverse factor has modulus one and preserves an odd aspect envelope. The selected direct entry vanishes through third canonical order throughout a regular planar neighborhood, so its transverse jet does not supply an additional term at this order.

This is a complete selected coefficient for a prepared local retained-cluster model. The actual full-space comparison at the required order, complete Weyl-compatible packet, other background contributions and asymptotic four-quantum emission remain open. It is not yet an outgoing BFSS theorem comparable to the preceding binary result.

## Singleton collision structure

The [singleton fast calculation](../work/singleton-fast-flux-obstruction.md) gives the exact pair-vacuum quantum metric

$$
\|\nabla_{\dot d}\chi_{ab}\|^2=2|\dot d|^2/|d|^2.
$$

Its derivative lies entirely in the neutral two-quanta fast eigenspace. The vacuum-derivative constituent of the frozen Schur symbol, retaining slow kinetic energy in the inverse, is

$$
-\sum_{a<b}
\frac{2|\xi_a-\xi_b|^2}
{|d_{ab}|^2(2|d_{ab}|+|\xi|^2/2-E)}.
$$

Its low-momentum expansion and high real-momentum behavior have different differential orders. This constituent does not determine the full moving-slice Schur operator, whose metric terms and supersymmetric cancellations must also be retained. Nor can a real-covector estimate be applied directly to high-degree evanescent Hankel solutions.

At a pair collision the normalized vacuum has no norm-continuous extension in its fixed fast Hilbert space. The singleton expansion ends when the pair separation is of order one, corresponding to angular distance $r^{-1}$ at total radius $r$. The disappearing oscillator must then be replaced by the nonabelian child channel.

For the algebraic continuation of the inverse-square angular multiplier over the full free Cartan sphere, the note proves unboundedness in the free radiation norm on every nonzero physical ordinary type. Its collision singularity sends high harmonics into low harmonics with only algebraic suppression, whereas free outgoing observation is factorially small at high degree. An explicit Jacobi calculation gives powers $n^{-3}$ and $n^{-2}$ for inverse-square and inverse-cube separation coefficients. This rules out a termwise estimate for those globally continued coefficients; it does not establish the same statement for a specified regular-cone cutoff or for the complete reconstructed radiation map.

## Enlarged nonlinear core

The [perpendicular-mode extension](../work/nonlinear-perpendicular-extension.md) adds two genuine color-spin-two modes to the complete diagonal shear core. The exact invariant subsystem has $X_i=x_iT_i$ for $i=1,2,3$, one diagonal traceless matrix $X_4$, and the other matrices zero. The nonlinear Gauss and every spatial angular momentum vanish identically. Its new perpendicular linear blocks have coefficient $6q^2$ and are not gauge or rotation tangents.

A globally nonsingular symplectic Floquet frame and its fast-action correction give slow zero-sum three-vectors $s,b$ and momenta $p_s,p_b$. The leading averaged Hamiltonian is

$$
\frac14(|p_s|^2+|p_b|^2)
+\kappa|s|^4+\frac43|s|^2|b|^2
+\left(2\kappa-\frac43\right)(s\cdot b)^2
+\frac14\left(\kappa-\frac47\right)|b|^4,
$$

with the same $\kappa\approx0.726602434$ as the shear-only core. The new coefficient satisfies the analytic lower bound

$$
\kappa-\frac47\ge\frac{25}{42}-\frac1{\sqrt3}>0.
$$

The quartic energy is therefore coercive. Finite-order averaging gives confinement for every prescribed polynomial time for configurations of size $\varepsilon$ and slow Floquet momenta of size $\varepsilon^2$, with an exponent-dependent smallness threshold. The physical new matrix velocity can have size $\varepsilon$ because the mode itself oscillates in fast time. The original fast action differs from the modified action by $O(\varepsilon^2)$, unlike the shear-only estimate. The exact subsystem still omits other BFSS modes and fermions; full classical stability and quantum point spectrum remain unresolved.

## Verification and continuation

The new finite contact contraction and new Jacobi coefficient calculation were executed. A new 40-digit inverse-cell quadrature agreed with the analytic nonlinear coefficient identity and mixed coefficient; this was floating-point evidence, not an interval enclosure. The core packet argument is an explicit finite recurrence with power estimates; no numerical stability assumption enters it. Unchanged earlier certificates were not rerun. Fifteen changed Markdown artifacts passed source publication checks for links and anchors, equation tags, math delimiters, environment balance, row delimiters, whitespace and control characters. These checks do not replace independent mathematical review. Research writes stayed inside this unit and temporary locations; retained derivations use this unit's sources and the named primary reference.

The main new stationary combination is an exact radiation-free core coordinate with an explicit improved conservative defect. The missing condition is now displayed as a conservative and transverse conormal equation. The higher-pair calculation removes a genuine incomplete-row issue but still requires physical propagation. No exact positive eigenvalue or unbounded positive point-spectrum sequence has been established. The exploration goal remains active.
