# Research batch 052

Date: 2026-10-16. The assertion that the positive point spectrum is unbounded at every fixed rank $N\ge3$ remains **unresolved**. This batch completes the unrestricted SU(3) positive-threshold resolvent and its critical spatial estimate, and proves finite total SU(4) positive point multiplicity below every finite ceiling. It also obtains a real-energy local observation with the full original incoming normalization, propagates the same compact source through a finite physical return, and gives a broader anisotropic quantum obstruction near the recurrent torus. No new parent eigenvalue or upper bound on the entire positive point spectrum follows. The new deductions await independent review.

The unit [ENTRY](../ENTRY.md) was read in full. The preceding goal turn made substantive progress and was published as [batch 051](batch-051.md). The source authority and physical operator are unchanged. The compact-core, binary and quartic parameters below retain their distinct scaling conventions.

## Unrestricted threshold resolvent

Let $H=H_3$, let $\tau>0$ be an actual SU(2) child eigenvalue, and let $P_\tau$ be the complete orthogonal parent eigenprojection at that energy, possibly zero. Put $Q_\tau=1-P_\tau$ and $\rho=\langle X\rangle$. On a sufficiently small neighborhood of $\tau$,

$$
\boxed{
(H-z)^{-1}=-\frac{P_\tau}{z-\tau}+\mathcal R_{\mathrm{reg}}(z),
\qquad
\mathcal R_{\mathrm{reg}}(z)=Q_\tau(H-z)^{-1}Q_\tau.
}
\tag{1}
$$

For every $s>1$, the regular part is bounded from physical $\mathcal H_s$ to $\mathcal H_{-s}$ and has separate norm-continuous limits from both physical half-planes, including tangential approaches to $\tau$. The two limits may differ because other channels remain open. All angular types and the full continuous child are retained. The result removes the finite high-ordinary-sector restriction of the earlier threshold theorem.

The first completed step is exact high-momentum closure. At the previously fixed regular reference, the massive normalization

$$
P=J_dD^{-1/2},\qquad F=ED^{-1/2},\qquad
D=T+\gamma-(z-\tau)
\tag{2}
$$

makes the opening return $T-(z-\tau)+V(z)$ with $V$ bounded of differential order zero. The exact finite reference coordinates and the inner Gram collar remain. The weighted free inverse makes the complete return identity plus a compact operator. An exact smooth decomposition using $(1-\chi_\Lambda(T))/(T-(z-\tau))$ then eliminates high momentum at large fixed $\Lambda$ without changing the reference or treating a smooth cutoff as a projection.

At the threshold, the high component already has positive spatial weight. The reflected three-power source estimate on the low component gives an iterative gain into $L^2_q$ for some $q>0$. Its actual reconstructed regular source $\mathfrak F$ belongs to $\mathcal Y_{3+q}$. The complete symmetric return has the form

$$
\mathcal L^\pm=\mathcal A_{\mathrm{loc}}
-\mathfrak F^*G_{\mathrm r}^\pm(\tau)\mathfrak F,
\qquad \mathcal A_{\mathrm{loc}}=\mathcal A_{\mathrm{loc}}^*.
\tag{3}
$$

The self-adjointness in (3) uses the true Gram collar. A homogeneous return coordinate therefore has zero imaginary pairing for this same regular source.

The second completed step is a source-specific radiation-free division theorem. For the actual atom-free reference $K=H_{\mathrm r}$, a source $G\in\mathcal Y_a$, $a\ge2$, satisfies

$$
\boxed{
\operatorname{Im}\langle G,(K-\tau-i0)^{-1}G\rangle=0
\quad\Longrightarrow\quad
v=(K-\tau\mp i0)^{-1}G\in D(Q).
}
\tag{4}
$$

The proof avoids an unproved energy derivative estimate. A smooth spectral localization $g=\chi(K)G$ belongs to $D(A^2)$ by the existing physical weight and current-domain estimates. If its real boundary pairing is $m\ne0$, the auxiliary operator $K-m^{-1}|g\rangle\langle g|$ retains compact Mourre and local Dini estimates. Its rank-one scalar resolvent diverges at $\tau$. If it had no eigenvalue there, the strict local LAP would make that scalar bounded, a contradiction. Its resulting true eigenvector puts $g$ in the range of $K-\tau$. When $m=0$, replace $g$ by $[1+\varepsilon(K-\tau)]g$; its boundary pairing has nonzero linear coefficient $2\varepsilon\|g\|^2$, and the original source is recovered exactly afterward. The spectrally separated part has an elementary form inverse.

For this particular response, the desired vertical estimate follows as a consequence:

$$
\left|\langle G,[(K-\tau-i\eta)^{-1}-(K-\tau-i0)^{-1}]G\rangle\right|
\le\eta\|v\|^2.
\tag{5}
$$

This is not a uniform energy derivative bound. Applied to (3), it identifies the full threshold return kernel with the actual physical eigenspace.

True pole subtraction then follows by compactness and physical orthogonality. If normalized reduced physical responses were unbounded, their exact extracted coordinates would have a convergent subsequence in the compact return equation. Reconstruction would give a nonzero threshold eigenvector, while the true projection keeps it orthogonal to that eigenspace. An augmented Fredholm estimate using the finite physical orthogonality equation gives norm continuity of the reduced inverse. No derivative of the reference or return matrix is required.

Derivation: [opening elimination](../work/smooth-opening-return-elimination.md), [smooth-cutoff converse](../work/smooth-opening-return.md), [bordered return](../work/positive-threshold-bordered-return.md), [optical source](../work/positive-threshold-optical-source.md), [radiation-free division](../work/radiation-free-source-division.md), and [continuous threshold resolvent](../work/su3-positive-threshold-continuous-resolvent.md).

## Critical spatial estimate

The same actual return also gives boundedness at the critical weight $s=1$. The nine-dimensional free estimate already controls $R_0:L^2_1\to L^2_{-1}$. Although that endpoint map is not norm continuous at zero, it becomes compact and norm continuous when only the source weight is increased to any $\sigma>1$. The actual interaction supplies precisely that improvement:

$$
V:L^2_{-1}\longrightarrow L^2_{3/2}.
\tag{6}
$$

Thus the complete critical return is again a norm-continuous compact Fredholm family. The same physical normalization and orthogonality argument prove the reduced endpoint bound.

Combining this with the nonthreshold theorem, for every compact $I\Subset(0,\infty)$ and the true finite local point removal $Q_I$,

$$
\boxed{
\sup_{\lambda\in I,\ 0<|\mu|\le1}
\|\rho^{-1}Q_I(H_3-\lambda-i\mu)^{-1}Q_I\rho^{-1}\|
<\infty.
}
\tag{7}
$$

For an independent outer kinetic operator $T_y\ge0$, any fixed bounded positive-window child factor $\omega$, and the exact correlated product shell, this implies

$$
\boxed{
\|\chi_{\rho\le\delta R}Q_I\omega(H_3)
\mathbf1_{\{|H_3+T_y-E|\le cR^{-2}\}}\|
\le C_I\sqrt c\,\delta.
}
\tag{8}
$$

The estimate is uniform in the large outer scale and permits arbitrary child/outer energy correlations. It supplies the unrestricted positive-threshold child localization input for a higher-rank current. Passage to an actual extraction still requires its source and geometry estimates. Neither endpoint norm continuity nor a growing-energy bound for $C_I$ is claimed.

Derivation: [unrestricted threshold endpoint](../work/su3-positive-threshold-endpoint.md).

## Real-energy local normalization

The unchanged fifth-order binary preparation has its original source rank $n_h\le Ch^{-2}$ and its actual spectral-diagonal residual $b=O(h^6)$, with every atomic fiber retained. A dimension-independent maximal Cauchy-transform estimate controls the complete original incoming coefficient matrix on one common set of energies.

On a window $J_h=[E_*-h,E_*+h]$, outside an exceptional set of measure $O(h^{9/8})$, the full matrix and its inverse satisfy, uniformly for $0<\eta\le h$,

$$
A_\eta(e)=I+O(h^{3/2}),\qquad
A_\eta(e)^{-1}=I+O(h^{3/2}).
\tag{9}
$$

The exact fixed-input decomposition, with the complete detector row and full incoming drift, then gives

$$
\boxed{
\text{normalized detector error}=O(h^{35/8})=o(h^{13/3}).
}
\tag{10}
$$

The defining leading-image detector continues the original nonzero local observation uniformly across that same window. After excluding the null exceptional spectral set needed for boundary identification, this gives a nonzero real-energy local normalized observation on a set of measure $2h-O(h^{9/8})$. A fixed-$h$ LAP identifies the boundary field; no semiclassically uniform physical LAP constant is used to prove the exceptional-set bound.

This theorem inverts the full original coefficient matrix, not one selected scalar entry. It retains both physical Cauchy rows, the original source space and normalization, all atoms, and the entire compact collar forcing. It does not prove that the residual's absolutely continuous spectral diagonal is nonzero. A prescribed discrete candidate energy can lie in the exceptional set, so no eigenvalue exclusion follows.

Derivation: [stationary good energy normalization](../work/stationary-good-energy-normalization.md).

## Prepared channel comparison and jump

There is a separate real-energy comparison for the same fully prepared binary outgoing coefficient. Its retained time graph is bounded, so its exact energy profile $\beta_h$ satisfies

$$
\|\beta_h\|_{L^2(dE)}=1,\qquad
\|h\partial_E\beta_h\|_{L^2(dE)}\le C,
\qquad
\operatorname*{ess\,sup}_E\|\beta_h(E)\|^2\le C/h.
\tag{11}
$$

The complete physical/channel comparison has $L^2(dE)$ error $O(h^5)$. Chebyshev and (11) give a surviving set of measure at least $ch$ on which the separately normalized actual energy fibers differ by $o(h^{13/3})$. Any additional bad set of measure $o(h)$ may be removed. The result concerns the whole fixed channel energy rectangle, not a prescribed width-$h$ interval. For a selected reducing channel its actual mass denominator is retained; it cannot be replaced by one.

The connection to the original stationary observation has a concrete missing term. For the future wave operator

$$
W_+=\lim_{t\to+\infty}e^{itH/h}Je^{-itK/h},
$$

the stationary ket is

$$
\Psi_+(E)=J_E-R_H^-(E)(H-E)J_E.
\tag{12}
$$

The incoming resolvent in (12) is fixed by Abel averaging. The adjoint coefficient row uses the outgoing resolvent, consistently with the earlier extraction. An outward cap that has a small outgoing return can still have an incoming on-shell contribution. The difference is exactly

$$
(R_H^-(E)-R_H^+(E))q_{+,E}
=-2\pi i\,\frac{dP_H}{dE}(E)q_{+,E}.
\tag{13}
$$

An exact free fiber calculation exhibits its nonzero normal-root residue. The remaining task is a lower bound for the same mixed incoming observation of this spectral jump, or an exact synthesis identifying it with the prepared local family. Neither a small exceptional set nor the coefficient nonconcentration in (11) supplies that lower bound. All cap, lateral, fast and true point terms remain in the one-ended identity.

Derivation: [prepared good-energy comparison](../work/binary-prepared-good-energy.md) and [one-ended spectral jump](../work/binary-one-ended-spectral-jump.md).

## Finite return of the same core source

In the compact-core scaling $\varepsilon=h^{1/3}$ and $T_h=\varepsilon^{-4}(P_h-1)$, keep exactly the height-independent source $g_h(x)$ and complete physical frame from batch 051. A finite collection of actual central returning sections $\Sigma$ can be chosen after the outgoing trajectory leaves a larger fixed local tube. The same source satisfies

$$
\boxed{
\|D_{\Sigma,h}(T_h-x-ih^{2/3})^{-1}g_h(x)\|
\ge ch^{1/6},\qquad
\|D_{\Sigma,h}(B_h-x-ih^{2/3})^{-1}\mathbf F_h\|
\ge ch^{5/6}.
}
\tag{14}
$$

Both conclusions hold at each fixed height $h^\beta$, $0<\beta<3/4$, with the corresponding background factor $h^{\beta+1/6}$. No new source is inserted along the excursion.

The full constrained symplectic slice has 32 transverse canonical modes after the central tangent is removed. Its global involution splits them into 22 even and 10 odd modes. A finite physical Poisson construction carries the full matrix transport through configuration caustics and turning points, retaining the Clifford connection and Maslov factors. Complete-current matching at the departure overlap preserves the original source and the total bulk error $O(h^{3/8})$. The signed correlated resolvent inequality then applies at the new returned current.

The sections are simple crossings $d=0$ with $p_d\ne0$. Their full color phase matrix $Z=(X,P)$ has rank five, while the breathing-core orbit has rank three. Its smallest nonzero singular value stays positive on each chosen compact family of propagation segments. The directly transported returning packet therefore has arbitrarily high algebraic suppression against the shrinking breathing-core incoming port. This does not bound the entire resolvent's incoming coefficient: longer paths and interference remain.

Derivation: [finite central return response](../work/finite-central-return-response.md), [full transverse return](../work/full-transverse-central-return.md), and [finite-time quantum return](../work/finite-time-quantum-return.md).

## Actual anisotropic coupling

The exact constrained family

$$
X_1=uT_1,\quad X_2=uT_2,\quad X_3=vT_3,
\quad X_4=dD,\quad X_5=eE
$$

extends the central branch and contains an exact binary subfamily. Its complete bosonic potential is

$$
V=u^4+2u^2v^2+2u^2(d^2+3e^2)+4v^2d^2.
\tag{15}
$$

Gauss and ordinary angular momentum vanish identically. About $u=v=x$, $d=e=q$, the physical mass-normalized shear/Cartan-imbalance block has stiffness

$$
K(t)=
\begin{pmatrix}
4q^2&-4\sqrt3xq\\
-4\sqrt3xq&6x^2
\end{pmatrix},\qquad
\det K=-24x^2q^2.
\tag{16}
$$

It gives genuine transverse mixing and an explicit nonzero short-time mixed-Hermite coefficient for a specified coherent test polarization. That polarization is not assigned to the full prepared source without a matching calculation.

The same phase-rank argument separates every fixed compact central segment from the binary fast-vacuum phase bundles, which lie in a common color subalgebra of dimension at most four, and from the three-body Cartan bundle, of dimension at most two. Thus finite-time mixing does not by itself move a shrinking full physical packet into either separated vacuum bundle at leading order. Arbitrary-order local overlap suppression requires the matching finite moment and approximation order. It is not a statement about a global scattering projection or a resonance width.

Derivation: [anisotropic coupling and channel separation](../work/anisotropic-corridor-channel.md).

## Positive spectral alternative

The same compact source also admits a positive two-height diagnostic. At $\eta=h^{2/3}$ set

$$
K_\eta=2(T_h-x-2i\eta)^{-1}-(T_h-x-i\eta)^{-1}.
\tag{17}
$$

This combination annihilates a true atom at the central energy exactly and satisfies $\operatorname{Im}K_\eta=3\eta K_\eta^*K_\eta\ge0$. The actual source identity yields an alternative:

* The detector response to $K_\eta G_h$ is at least $ch^{1/6}$, its positive source filter is at least $ch$, and the complete-frame two-height background has a response at least $ch^{5/6}$.
* The known actual witness has spectral mass at least $ch^{1/3}$ in the physical window $|H-(E+x)|\le A h^{7/12}$.

Here $E=h^{-4/3}$, so the second width is $AE^{-7/16}$; its normalized energy width is $Ah^{23/12}$. Both branches have finite positive compact-domain certificates with explicit propagation and spectral-tail errors. The cancellation removes only the atom exactly at the center. Distinct nearby or farther atoms may supply the first filter, and atoms may supply the second concentration. This is not a proof of positive continuous spectral density or of the original radial bump's radiation pairing.

Derivation: [target-height positive spectral alternative](../work/target-height-positive-spectral-alternative.md).

## Recurrent torus spectator alternative

Let $z=(a,b)$ be the 33 configuration variables in the invariant factor and $W=(s,c)$ the remaining twelve. Their exact scalar coupling is biquadratic, $W^2z^2$. Every operator acting only on $ab$ commutes with the pure spectator kinetic, quartic and linear Clifford terms. This permits a finite normal form of any prescribed fixed order without classifying the spectator dynamics.

For every fixed integer $N\ge4$, the actual $ab$ transformation removes terms with unstable factors and no stable factor, and the reverse terms. Every mixed stable/unstable monomial remains, including all resonances. The resulting full-operator residual gap is

$$
\|P_{h,R}v\|\ge\frac{ch}{\log(1/h)}\|v\|
\tag{18}
$$

for $ab$ phase-space radius $\rho_N=\varepsilon_Nh^{1/(2N)}$, provided the enlarged $ab$ collar is negligible and

$$
\||W|^2v\|\le d_N^2h^{1/2-1/(2N)}\|v\|.
\tag{19}
$$

No spectator momentum restriction is imposed. The arbitrary-candidate inequality keeps residual, collar mass and the spectator fourth moment explicitly. A normalized $ab$-localized candidate with target residual $o(h^{4/3})$ must therefore satisfy

$$
\||W|^2v\|\ge c_N\frac{\sqrt h}{\rho_N}.
\tag{20}
$$

A slow diagonal of these proved finite statements gives some $\rho_*(h)\to0$ with $\log\rho_*/\log h\to0$, while the allowed spectator configuration width is $h^{1/4+o(1)}$. At each $h$ only one finite canonical construction is used. No infinite normal-form convergence or fixed full-neighborhood gap is claimed.

All 45 coordinates, the full Clifford matrix, inherited covariance and the minimal–maximal adjoint pairing remain. Sufficient spectator excitation, collar mass and concentration outside the recurrent neighborhood are the explicit remaining alternatives.

Derivation: [finite normal form](../work/recurrent-torus-finite-order-normal-form.md), [mixed commutator](../work/recurrent-torus-mixed-commutator.md), and [spectator threshold](../work/recurrent-torus-spectator-threshold.md).

## Unrestricted SU(4) first moment

For the complete physical SU(4) Hamiltonian, every finite ceiling $M$ has a constant $C_M$ such that

$$
\boxed{
H_4\psi=E\psi,\quad0<E\le M
\quad\Longrightarrow\quad
\|\langle X\rangle^{1/2}\psi\|^2\le C_M\|\psi\|^2.
}
\tag{21}
$$

This is uniform over every angular type, superspin, child threshold and zero branch. In particular,

$$
\boxed{
\sum_{0<E\le M}\dim\ker(H_4-E)<\infty.
}
\tag{22}
$$

Thus positive SU(4) eigenvalues cannot accumulate at zero, even with varying angular labels. Equation (22) leaves their existence and their behavior as $M\to\infty$ open.

The completed geometric step is one global convex degree-five principal field with every required $31$, $22$ and $211$ inactive child direction. Six pair-radius modifications extend the binary field. Their nonzero supports are disjoint; overlapping pair tubes lie in protected binary plateaus where both modifications vanish. An explicit slow logarithmic floor controls the entire new transition, including degenerate old plateau edges, with the actual common sum of tree weights. The leading normal weight correction has an exact critical cancellation, and incompatible trees have the required suppressed weight.

The finite-cutoff regularization of this final nested field has a uniformly positive current remainder and uniform weighted bounds for both the current and its charge commutator. It preserves exact child independence for every finite cutoff. These are the bounds needed to pair the actual two-column charge source, rather than differentiated or separately over-weighted conic sources.

The physical assembly retains the full $H_3$ and both full $H_2$ factors in coarse charts. The projection comparison extends to the actual eighteen-dimensional macro field in a $211$ chart: the inner projection commutes with that macro field, and the improved macro derivative of the fast complement makes its current cost quadratic and summable. On common refinement patches, the finite row connection cancels the signed IMS term before positivity is applied. The hybrid child row resums the deep internal interaction before an outer weight is inserted.

The resulting weak identity has a positive energy bounded by $C_M\|\psi\|^2$, uniformly in the current cutoff. Its absorption uses only the upper ceiling $M$, the fast gap and fixed geometric margins. Normalized charge partners have bounded norm and carry factors $\sqrt E\le\sqrt M$; no inverse-energy constant or lower child spectral gap occurs. Monotone convergence and complete physical reconstruction prove (21). Uniform tails and local Rellich compactness then prove (22).

This is a weak eigenstate theorem. It does not construct a self-adjoint global SU(4) Mourre generator or a full SU(4) limiting absorption principle. Its proof does not require a quantitative rate from the new SU(3) endpoint theorem.

Derivation: [bounded binary field](../work/bounded-binary-cluster-current.md), [pair stratum field](../work/su4-pair-stratum-current.md), [convex normal floor](../work/convex-normal-radius-floor.md), [gauge composition](../work/gauge-composition-current.md), [bounded pair current](../work/bounded-pair-cluster-current.md), and [global SU(4) first moment](../work/su4-global-current-first-moment.md).

## Captured quadratic clock

For the unchanged binary captured class, a time-independent physical clock form $q_T$ has a globally bounded energy-compressed first commutator and obeys

$$
\boxed{
|q_T(Wf,Wg)-\langle f,T_Kg\rangle|
\le\frac{Ch^2}{R_t}\,\mathfrak n_t(f)\mathfrak n_t(g).
}
\tag{23}
$$

The actual two-insertion Gram estimate controls the centered endpoint at infinity; a half-position Cook moment controls the remaining quadratic endpoint term. The global compressed commutator is proved on the specified ordinary sector using the actual projected clock and intrinsic metric contraction. Continued capture of an arbitrary exact physical evolution is not assumed.

The same terminal birth has error $Ch^{12}R_t^{-5}$, and retained histories at their common future time have error $Ch^{i+j+2}/R_t$. For the complete globally filtered prepared endpoint, the physical half-position comparison is

$$
\|\langle x\rangle^{1/2}e_0\|\le Ch^5.
\tag{24}
$$

These are quadratic-form and physical endpoint bounds. The exact mixed Heisenberg identity still contains a force term with the physical evolution of the initial retained approximation in one slot. The controlled quadratic integral does not bound that mixed term in unrestricted output norm. Accordingly the full $T_KW^*$ graph and a uniformly differentiated radiating coefficient remain unproved.

Derivation: [binary quadratic clock comparison](../work/binary-quadratic-clock-comparison.md).

## Research implication

The regular SU(3) positive-axis inverse now includes the previously missing unrestricted child thresholds. The exact source division and true pole subtraction separate that analytic regularity from the still unknown positive eigenvalues. They supply qualitative tools for higher-rank localization and real-energy source analysis, without a high-energy loss estimate.

The SU(4) current closes its first-moment and finite-window point-compactness problem without a child threshold gap. The next spectral tasks there are a global current-domain and regularity construction, or a direct analysis of the remaining positive eigenfields. Finite multiplicity below each ceiling remains compatible with the asserted unbounded sequence.

The scattering routes have narrower remaining targets: the full local incoming normalization is controlled on most energies, but its identification with the same global binary spectral column requires the mixed jump in (13). The compact source survives finite physical returns, but those returns stay separated from the shrinking core port and the asymptotic vacuum bundles on fixed time intervals. Long coherent histories or an actual conversion coefficient remain necessary for a radiation conclusion. The quartic route now measures the spectator excitation needed to evade its wider invariant-factor obstruction.

The original exact point-spectrum assertion remains the objective. A local observation, a positive-height response, a finite return, and a spectral concentration certificate are not substitutes for either an unbounded sequence of true parent eigenvalues or a boundedness theorem at one rank.

## Record and validation

The new anisotropic polynomial and exact invariant-family closure received a symbolic calculation. All delegated branches finished and their artifacts are frozen. All 29 changed Markdown documents passed publication source checks for local links and anchors, equation tags and environments, display delimiters, control characters, whitespace and final newlines. The delimiter checker was corrected to distinguish valid LaTeX row spacing from a display opener; no derivation change was needed. Final summary edits were checked separately with all other artifact hashes held fixed. The scoped Git whitespace check also passed.

No unchanged trajectory, Floquet integration or earlier numerical certificate was rerun. These checks do not constitute mathematical review. The new deductions await independent review; the assertion remains unresolved and the exploration goal remains active.
