# Batch 043: Global rank-four deformation and source-sensitive core response

Date: 2026-10-14. Classification: **progress**. The assertion that the exact positive point spectrum is unbounded at every fixed rank $N\ge3$ remains **unresolved**. No new positive BFSS eigenvalue has been constructed or excluded at all energies. The root [ENTRY](../ENTRY.md) was read in full at the start of this batch.

This batch constructs the actual global SU(4) balanced deformation and its Fredholm essential spectrum, improves the compact supersymmetric core to a sector where the established high-row boundary theory applies to its entire multiplet, and gives source-specific response and overlap estimates. A new full-fiber quantum bound excludes a controlled growing-profile class near a comparable-amplitude quartic critical orbit. The stationary calculation distinguishes a forbidden lowest exit in the original negative-sign sector from a nonzero local passage in the positive-sign sector, while making the missing global matching data explicit.

## Global SU(4) deformation

The [global construction](../work/su4-cluster-compatible-deformation.md) uses the same actual SU(2) and SU(3) child maps already established in the unit. It gives a single equivariant map $\Phi_s^{(4)}$, a real diffeomorphism for real $s$, with bounded displacement from ordinary dilation and a common holomorphic physical form:

$$
|\Phi_s^{(4)}(X)-e^sX|\le C|s|,
\qquad
|q_{4,s}[u]-q_4[u]|
\le C|s|\bigl(q_4[u]+C\|u\|^2\bigr).
$$

The complete noncommuting children remain in fixed narrow relative cones, with no independent absolute position, angular, occupation or energy cutoff. The physical domain is obtained from the actual compact charge core and exact density. A separate ungauged child singlet condition is never imposed.

Three new inputs close the previous assembly gap. The [finite cluster cover](../work/su4-cluster-cover.md) treats the $3+1$, $2+2$, $2+1+1$ and regular strata of the normalized commuting set. External curvature gives $V\ge c\rho^2|Y|^2$ on each selected relative tube; the complement of the fixed-fast-width cover has $V\ge c\rho^2$. The actual weighted kinetic estimate $\|\langle X\rangle^{-1/2}\nabla u\|\le C\|u\|_{\mathcal Q_4}$ then gives exterior form commutators $O(R^{-1/2})$, with compact errors only at bounded interfaces.

The [double-singleton form](../work/su4-double-singleton-form.md) retains the new three-block cubic interaction and its purely fast Yukawa term. A true-normal positive frozen charge form and its covariant Gaussian control the unrestricted SU(2) child. A scalar-normal trivialization retains the connection needed to identify its independent ungauged derivative. The exact complementary inverse has Hilbert norm $O(R^{-1})$, and the fixed-projection Schur form tends to $H_{2,\theta}+e^{-2i\theta}T_{18}$. The [regular six-root form](../work/su4-regular-normal-form.md) supplies the corresponding child-free statement with model $e^{-2i\theta}T_{27}$ and direct complex error $O(R^{-1/2})$.

The [overlap calculation](../work/su4-cluster-overlap.md) aligns the gauge-vertical first-jet discrepancy before blending. On a $2+1+1$ collar a bounded nonhomogeneous child correction leaves a genuine $O(|s|/\rho)$ normal-jet difference. Exact equality is required only where it actually holds, including the final regular zero section. Direct binary-to-regular collars retain the SU(3) child's own slow partition transition. After alignment, the actual charge difference is $O(|s|R^{-1/2}):\mathcal V\to L^2$ on the cancelling physical graph. Partial gauge alignment is handled by the finite full-fermion multiplier on physical states. This controls the whole form and both mixed blocks, without assigning a small norm to composition by a shifted child coordinate.

## Rank-four channel spectrum

Write $a=e^{-2i\theta}$. The root [channel-spectrum derivation](../work/su4-channel-spectrum.md) proves the full $3+1$ model spectrum and its uniformly bounded form inverse away from that spectrum. Fourier transformation in the center variable reduces it to $H_{3,\theta}+at$; compact $t$ uses the actual child resolvent, and large $t$ uses the child common-form coercivity. The model spectrum and Fredholm essential spectrum coincide. Together with the established full two-child tensor theorem, this gives

$$
\boxed{
\sigma_{\mathrm{ess,F}}(H_{4,\theta})
=\Sigma_{4,\theta}
=\bigl(\sigma(H_{3,\theta})+a[0,\infty)\bigr)
\cup
\bigl(\sigma(H_{2,\theta})+\sigma(H_{2,\theta})+a[0,\infty)\bigr).
}
$$

The displayed set is closed. Both child spectra lie in the closed dilation wedge. The $2+1+1$ and complete-breakup model sets are already contained in the displayed union. All nonreal child poles remain; equal-child exchange is imposed on the actual tensor model and its escaping packets.

The global proof does not infer a Dirichlet cone inverse from the full tensor inverse. It extends the small local Schur form by a slow cutoff, inverts the resulting full model, and reconstructs an exact local weak solution where the cutoff equals one. This keeps the nonlocal Schur term intact. The physical cover commutators then give a form parametrix. Actual compact-child approximations and escaping center packets give the opposite inclusion. The complement of $\Sigma_{4,\theta}$ connects to the initial coercive region along the ray direction, so the Fredholm index is zero and the resolvent is meromorphic there with finite-rank principal parts.

With $\mathcal P_j=\sigma_p(H_j)\cap(0,\infty)$ and $\Lambda_2=\{0\}\cup\mathcal P_2$, the positive real threshold set is

$$
\mathcal T_4=\mathcal P_3
\cup\bigl((\Lambda_2+\Lambda_2)\cap(0,\infty)\bigr).
$$

The known rank-three finiteness below every fixed energy and rank-two local finiteness away from zero imply that positive accumulation points of this set can occur only at positive SU(2) child energies. The zero in $\Lambda_2$ is spectral and does not assume a normalizable zero mode. These are full-spectrum statements; a selected exact superspin can admit fewer channels.

The [rank-four real-pole theorem](../work/su4-real-distorted-pole.md) uses the actual global Gaussian test families to exclude the entire distorted spectrum outside the wedge. For $E>0$ outside $\mathcal T_4$, a real distorted pole is equivalent to a physical eigenvalue, is semisimple, and has the same finite multiplicity. An explicit finite eigenspace transfer is defined through projections of entire test vectors; no complex evaluation of an arbitrary physical eigenfunction is assumed. The independently established first-order charge graph gives all sixteen closed continued charges on the actual common domain. The transfer intertwines them, and the full positive eigenspace has dimension $256m$ with equal parity dimensions $128m$. Positive child thresholds are excluded from this finite-pole statement.

## High-angular compact core

The [new core seed](../work/high-angular-compact-core.md) has ordinary type $\Lambda=(10,10,10,0)$, dimension $500256900$, even fermion parity and physical conjugation sign $-1$. Either allowed half-return character survives. It is an explicit compact induced section: the previous fermion seed is multiplied by a degree-twelve normal polynomial $(\det G)^2$ with Spin(6) type $(4,4,4)$. Orthogonal opposite chiral stabilizer types ensure that the exact half-return projection is nonzero. Schur orthogonality fixes its normalization directly.

The entire polynomial is squeezed with the normal variable. There is no spurious small normalization factor from evaluating an unsqueezed polynomial at the core scale. The actual transfer retains all fixed energy-graph bounds and residual $O(h^{4/3})$. Completing this seed by the local compact charge-polynomial construction gives exact superspin third row at least eight and ordinary third row at least six throughout the Clifford multiplet. Hence the established high-row LAP and matching construction now apply to every constituent. This removes the lower-row issue of the preceding core; it does not give a vanishing width or simultaneous parity center.

The root [rectangular signed mesh](../work/rectangular-signed-threshold-mesh.md) extends the admitted child construction to every fixed even $m\ge6$ for parent $(m,m,m,0)$. Children $(a,m-2,0,0)$ couple through a unique outer-$44$ row and relative harmonic degree $a$, with physical sign $(-1)^a$. Explicit neutral highest vectors have fast occupation $m-4$ for the even family and $m-2$ for the odd family. Their actual child eigenvalues give both signed meshes $O(E^{-1/2})$ and the actual essential-ray sequences. In particular the new ordinary core sector still has a dense signed threshold mesh. This is not an assertion of the same mesh in each selected exact superspin.

## Actual compact response

The [charge background factorization](../work/compact-charge-background-factorization.md) retains the actual complementary charge domain. For the balanced compact parity frame, one charge has block form $q=\left(\begin{smallmatrix}a&L^*\\0&C\end{smallmatrix}\right)$, with $L^*L=\Delta I$ and $A=C^*C\ge0$. After the scalar symmetry reduction, let

$$
H(z)=L^*(A-z)^{-1}L=h(z)I,
\qquad h(z)=\int\frac{d\mu(t)}{t-z},
\qquad \mu([0,\infty))=\Delta.
$$

The two exact Feshbach functions are

$$
\boxed{F_E(z)=a^2-z(1+h(z)),\qquad
F_O(z)=\frac{a^2}{1+h(z)}-z.}
$$

This also gives an explicit finite charge matching matrix at $z=w^2$. A mixed-parity charge kernel is a different condition from simultaneous zeros of the two Hamiltonian conservative parts. At a regular positive boundary, $\gamma_E(e)=e\,\operatorname{Im}h(e+i0)$ and $\gamma_O(e)=a^2\operatorname{Im}h(e+i0)/|1+h(e+i0)|^2$. Thus the zero-width condition is shared, but its value remains unevaluated. The exact integrated measure budget retains positive atoms, a possible atom at zero and singular continuous mass. It is not a pointwise bound on radiation.

The [compact-trial resolvent certificate](../work/compact-core-resolvent-certificate.md) now estimates the actual physical source response at positive imaginary height. For compact trial columns $w_j$, define $t_j=(H-\mathcal E-\zeta)w_j$, $W_{ij}=\langle t_i,t_j\rangle$, $b_i=\langle t_i,f\rangle$, and $q_i=\langle w_i,f\rangle$. For normalized $f$ and $\eta=\operatorname{Im}\zeta>0$,

$$
\left|\langle f,(H-\mathcal E-\zeta)^{-1}f\rangle-q^*W^{-1}b\right|
\le\eta^{-1}\sqrt{1-b^*W^{-1}b}.
$$

The Gram satisfies $W\ge\eta^2G$ on the trial quotient. Local charge-polynomial frames and the complete normal operator supply a finite compact-integral prescription for its entries, with transfer error $O(h^{1/3})$ in original energy units. No numerical evaluation of this Gram or uniform limit as $\eta\downarrow0$ is claimed. The exact parity response difference is $O(1/\mathcal E)$ at fixed height, while the presently justified normal-transfer error is only $O(\mathcal E^{-1/4})$; it cannot resolve the conservative-center displacement of order $1/\mathcal E$.

## High-child core barrier

The root [inner barrier](../work/high-child-inner-barrier.md) proves a source-specific estimate for the genuine high-first-row child eigenstates used in the mesh. For fixed lower rows, child type $\mu_a=(a,u,v,d)$ and energy $e\le C_0a^{2/3}$, the full orbital-plus-fermion angular identity gives centrifugal energy at least $a^2/(8r^2)$ for sufficiently large $a$. The full child quartic is nonnegative and its Yukawa matrix is bounded below by $-Cr$.

An exact radial Agmon identity, with $b=\epsilon a^{2/3}$ and truncated logarithmic weight $(a/4)\log_+(b/(2r))$, gives the complete eigenprojection estimate

$$
\boxed{
\|\mathbf1_{r\le r_0}\Pi_{a,e}\|
\le\frac Ca\left(\frac{2r_0}{b}\right)^{a/4},
\qquad r_0<b/2.
}
$$

At the parent core scale $r_0=O(E^{1/4})$ and the mesh scale $a\asymp E^{3/2}$, this is exponentially small as $\exp[-cE^{3/2}\log E]$. It controls all multiplicities of the chosen eigenspace and arbitrary spectators. Summing one selected mesh energy per distinct child type adds no channel-count factor, because a radial cutoff preserves their angular orthogonality.

For the decoupled child-plus-free-center model, the doubly compact-cutoff projected resolvent inherits this suppression divided by $|\operatorname{Im}z|$. It therefore remains negligible at polynomial imaginary resolution. The statement concerns direct projection in fixed child coordinates. Full parent interactions can transfer amplitude through other channels; no full outgoing self-energy bound follows. This identifies a concrete reason why the previous background operator-norm obstruction need not describe the actual compact source pairing.

## Comparable quartic quantum bound

The [phase-space gap](../work/comparable-phase-space-gap.md) supplies a quantum exclusion near the aligned comparable critical orbit at amplitude ratio $\gamma^2/t=1/10$. The [exact orbit transfer](../work/comparable-orbit-transfer.md) keeps fifteen induced orbit variables, thirty normal variables and the complete Clifford fiber. Its Jacobian half-density makes the transfer an exact isometry. The quotient kinetic metric has signature $(20,10)$ there; the explicit orbit Gram is singular instead at $\gamma^2/t=\mu/3$. Nonzero dynamical modes, including the certified complex growing pair, survive the quotient.

For the resulting loxodromic quadratic factor, the [logarithmic multiplier](../work/comparable-quadratic-log-bound.md)

$$
A=\log(1+|x|^2)-\log(1+|D_x|^2)
$$

has the exact positive commutator $i[Q,A]\ge7\beta/20$. A position/momentum projection bound proves strict positivity without selecting an oscillator state or a fermion energy. Compact stabilizer averaging preserves the physical covariance. Commuting a polynomial of degree $m$ with $A$ costs moments only through degree $m-1$; the actual curved coefficient remainder adds a controlled inverse-scale term.

With $M_k$ the full normal canonical-word norms through degree $k$, the actual compact physical residual satisfies, for every real $\lambda$,

$$
\|(\mathcal K_4-\lambda)U_R\phi\|
\ge
\frac{[cR-C(R^{-1/2}M_2+R^{-2}M_3+R^{-7/2}M_4)]_+}
{C\log(e+CM_1^2)}.
$$

Consequently $M_k\le C_0M^k$ through order four and $M\le\epsilon R^{3/4}$ imply a residual at least $cR/\log R$. This allows growing normal configuration width and momentum-divided-by-$R$ width of order $R^{1/4}$ when both amplitudes are comparable to $R$. The required moment bounds are explicit hypotheses. The accompanying localization estimate retains the collar derivative cost. Uncontrolled momentum tails, other relative orientations and the global minimal approximate-point spectrum remain open; no self-adjoint extension of the quartic expression is chosen.

## Stationary source and exit

The [long-pair support identity](../work/stationary-contact-long-pair-support.md) makes the earlier observation's occupation precise. The original dark inclusion $J^-$ has $L_{P,v}J_u^-=0$ for every pair of bend directions. Its regular Herglotz field therefore has zero frozen lowest-long-pair vertex even after angular differentiation. More decisively, the established exact representation selection excludes the entire $P_{002}$ occupation in $(\Lambda=(6,6,6,0),\mathsf C=-1)$ at every order. The nonzero $h^{4/3}$ output of batch 042 lies in $D_{220}$, whose principal scalar potential confines the outer radius. An exit from that sector must use an allowed higher occupation or another channel.

The [bright source](../work/stationary-bright-source-family.md) uses $J^+$ and belongs to physical sign $+1$, with an even disconnected shape profile. Its complete vertex is $L_{P,v}J_u^+=\sqrt{2\lambda}\langle v,u\rangle I$. The [actual bright stationary passage](../work/stationary-bright-long-pair-passage.md), including the scalar shape flow, regular focus, full internal transport and original two-row endpoint convention, proves

$$
\mathscr O_{P,E,h}^{(2),+}a_{+,E,\epsilon}
=h^{2/3}\mathcal V_{P,E,h}[g_\epsilon k_PC_\sigma]
+O(h^{3/4}),
\qquad
k_P=-3^{1/6}\Gamma(2/3)\sqrt{2\chi\lambda}\,v_E\kappa^{-2/3}\ne0.
$$

The first oscillatory endpoint tail cancels the prescribed inverse-gap endpoint map, leaving the $h^{3/4}$ remainder. The exact local physical Schur correction changes the complete Cauchy pair by $O(h^{3/2})$, so this leading law survives in an actual local stationary family. The source changes physical sector; shape parity cannot turn it into a negative-sign source. A local allowed long-pair coefficient still does not identify the actual global radiation of core matching data.

In the original negative-sign sector, the [higher-pair calculation](../work/stationary-higher-pair-transfer.md) evaluates the actual contact coefficient's two-order canonical transfer into the allowed $P_{004}$ target with three transverse and one in-plane polarization. The complete new transverse pair coefficient is $-2/s^2$, including potential, orbital Gauss and virtual cubic terms. After the full Clifford and Pin phases are retained,

$$
\|M\mathcal R_C\|^2=\frac{320\lambda}{s^8},
\qquad
\langle p_*,M(s_*)U_v\mathcal R_C\rangle
=\frac{8\sqrt{5\lambda}}{s_*^4}+O(v^{-2}).
$$

Thus the coefficient survives actual planar internal transport at large fixed speed. Its proposed composition has order $h^{13/3}$, but is still a symbol calculation. The [stationary transfer boundary](../work/stationary-equilateral-transfer-bound.md) proves the direct third-order coefficient vanishes on the full total-resonance surface, identifies its mandatory order-$h^3$ endpoint primitive, and reduces the small-error issue to a reverse prepared-detector bound. The [abstract pair-transfer estimate](../work/stationary-pair-transfer-bound.md) supplies precise amplitude and definite-phase hypotheses for an $O(h^3)$ bound; their full BFSS interaction representation is still required. If the selected adjoint row is $O(h^3)$, it sends the isolated earlier $O(h^{11/8})$ double-pair error to $O(h^{35/8})$. The stationary adjoint estimate, physical higher-order reconstruction and control of other input histories have not been completed.

## Complete Cauchy and global matching

The [incoming normalization](../work/incoming-coefficient-schur-normalization.md) gives an exact bounded Neumann inverse on a genuine Hilbert source subspace whose dimension may grow with $h^{-1}$. It restores a specified incoming coefficient exactly while leaving an explicit $O(h^{3/2})$ complete-trace defect in the kernel of that extractor. Even normalizing both retained propagation signs does not fix the high-fast pair. The [Cauchy obstruction](../work/stationary-cauchy-pair-obstruction.md) gives a rank-one closed-channel example where preserving a small approximate pair forces exponential growth, and records the conditional unique-continuation obstruction when a literal compact-fast zero annulus is included in the matching domain.

The [actual high-fast interface](../work/stationary-schur-interface-source.md) decomposes its coercive inverse as

$$
R_D=R_D^-\oplus R_D^++K(M_-+M_+)^{-1}K^*.
$$

The source-free interface value depends on the retained field on both sides and on the mixed conormal. Its return is $O(h^2)$ as a form operator, while an individual frozen carrier's high-fast boundary amplitude is already $O(h)$. The additional surface source needed to retain an originally prescribed complete pair is explicit and has not been shown to vanish for that pair.

The [reachable Gram](../work/contact-core-reachable-gram.md) evaluates contact rows of the actual finite matching reconstruction by an adjoint interior Poisson solve and the positive high-boundary inverse. The pole column includes both the interior eigenfield trace and its high-boundary feedback. Complete unfiltered contact Cauchy data are injective on the conservative finite kernel by Cauchy uniqueness. The prepared-polarization compression need not be injective or onto: its reach Gram, omitted-input Gram and interference matrix remain unevaluated.

The [global transmission formula](../work/stationary-contact-global-transmission.md) keeps the inhomogeneous high-boundary lift, every interior pole and the finite matching solvability defect. For a compact contact source it gives an actual finite formula for unit-current radiation when the compatibility row vanishes. Applying it to the whole cutoff source $[H,\chi]u$ of an exact local field gives exactly zero total radiation, including at a matching zero. Individual caps require their own compatibility and interference analysis. Thus the whole compact cutoff source cannot serve as a nonzero radiation minor. The known local remainder also requires a quantitative bound on this actual transmission map before it can be propagated to infinity.

## Threshold tail

The [dressed-charge calculation](../work/positive-threshold-dressed-charge.md) rewrites the actual annular $R^{-3}$ Hamiltonian Schur coefficient in terms of the normalized charge jet $q_6$ and the graph metric $M=48d^{-3}I$:

$$
\mathcal C_3(z)=\{S,q_6\}+\tfrac12\{M,H_2-z\},
\qquad
\Pi_\tau\mathcal C_3(\tau)\Pi_\tau
=\Pi_\tau\{S,q_6\}\Pi_\tau.
$$

The complete fast complement and every child state produced by its source are retained before external finite-window compression. The calculated kinetic symbol is $-d^{-3}(p_\parallel^2+\tfrac12p_\perp^2)$. The [static virial calculation](../work/positive-threshold-static-virial.md) evaluates the complete homogeneous quartic coefficient as $d^{-3}(3V_{4,\parallel}+2V_{4,\perp})$. It keeps the exact axial-gauge fast kinetic matrix and noncommuting child curvature in the fast Hessian. Cyclic trace identities evaluate this coefficient without simultaneously diagonalizing the child tuple.

The actual order-six charge coefficient is then classified: it is linear in internal slow Clifford generators and linear in child momentum or child commutator. The simultaneous sixteen-charge graph and stabilizer covariance fix its remaining tensors from the computed kinetic and quartic coefficients. This determines the Yukawa term as well and proves, on the stated fixed-window smooth annular form class,

$$
\boxed{
\mathcal C_3(z)=[H_2,\mathcal D]+48d^{-3}(H_2-z),
\qquad
\mathcal D=-id^{-3}(D_\parallel+\tfrac12D_\perp),
\qquad
\Pi_\tau\mathcal C_3(\tau)\Pi_\tau=0.
}
$$

The full same-energy block vanishes, including every child and Clifford multiplicity. Scalar positive Gram normalization followed by the finite-window unitary $\exp(R^{-3}\mathcal D_\Lambda)$ removes the entire first annular coefficient, leaving $O(R^{-4})$. Its outer derivatives enter only at $R^{-5}$ on this source class. The next coefficient is unevaluated. This is neither an expansion uniform at arbitrary physical outer momentum nor an all-order cancellation or threshold continuation theorem.

The [fermion normalization](../work/one-loop-fermion-normalization.md) separately computes compression of the actual slow Clifford observables: each internal generator has factor $1-d^{-3}$ and the central generator has factor $1-3d^{-3}$. Compression is not multiplicative and is not conjugation by a Clifford-space operator. The full on-threshold cancellation above uses the actual charge calculation; a classical equation-of-motion field change is not substituted for it.

## Check and provenance

Parallel work developed the high-angular seed, actual charge background and trial certificate, global rank-four form and overlaps, comparable-orbit quantum bound, stationary source/matching formulas and finite threshold jet. The root derived the high-child inner barrier, rectangular signed mesh and full $3+1$/rank-four model spectrum, and integrated the resulting scopes. No forum message was read or sent in this batch. One stationary subagent reported accidentally opening the other research unit's administrative entry overview while recovering its path; it read no partner input, work or result, used none of that overview in the derivation, and corrected its boundary immediately. All new artifacts and all subsequent work remained in this unit or temporary locations.

Three new computations were executed with `uv`, with their output preserved: the [static noncommutative trace certificate](../work/threshold-static-virial.py) has four exact zero residuals in its [output](../work/threshold-static-virial-output.txt); the [fermion normalization certificate](../work/one-loop-fermion-normalization.py) gives graph metric $48$, endpoint coefficient $24$ and the internal/central weights in its [output](../work/one-loop-fermion-normalization-output.txt); and the [new transverse pair certificate](../work/stationary_higher_pair_transfer.py) gives scalar $-2$ in its [original saved output](../work/stationary_higher_pair_transfer_output.txt). The last coefficient was also extracted for both source roots in a focused temporary version; only the saved root-12 execution is claimed by that output artifact. Unchanged certificates and trajectories were not rerun.

The thirty-one changed Markdown artifacts passed checks for local links and anchors, equation tags and delimiters, matrix environments, row endings, control characters, final newlines and whitespace. All three new Python sources passed AST parsing. Late summary and cross-reference edits also passed the corresponding source checks. Source checks verify artifact integrity; they do not constitute independent mathematical verification.

## Next direction

The central target remains an exact unbounded positive point spectrum theorem or its negation. The new high-row complete core permits the actual boundary machinery, but its source response at real conservative centers is still unknown. The direct high-child overlap barrier needs a controlled parent-channel transfer estimate before it can bound width. The quartic exclusion needs phase-space tail and additional-orientation control before it can become global. Stationary local signals must be evaluated on reachable core data and carried through the exact compatible transmission matrix. The global SU(4) theorem now supplies a full channel framework, while positive child thresholds and higher-rank gluing require their own analysis. [STATUS](../STATUS.md) records the continuing priorities.
