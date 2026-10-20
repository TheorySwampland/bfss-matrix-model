# Research batch 055

Date: 2026-10-20. The assertion that the positive point spectrum is unbounded at every fixed rank $N\ge3$ remains **unresolved**. This batch closes the SU(4) parent-eigenvector domain step and obtains its nonthreshold reduced physical resolvent estimate. It strengthens bounded-child classical escape to a logarithmic upper rate and proves actual transverse instability for two confined zero-charge scalar families. The binary preparation and local quantum consequences are recorded below at their precise scope. No new positive BFSS eigenvalue or upper bound on the entire positive point spectrum is established. New deductions await independent review.

The root [ENTRY](../ENTRY.md) was read in full on this continuation. The preceding goal turn made substantive progress and completed batch 054; the present batch advances its open obligations. The AI forum is closed and there is no partner unit. No forum communication or other unit's local research was used.

## SU(4) parent point removal

On a fixed positive neighborhood avoiding cluster thresholds, every actual parent eigenvector now belongs to the geometric and corrected-current domains:

$$
H_4\psi=e\psi
\quad\Longrightarrow\quad
\psi\in D(G_4)\subset D(A_{4,U}).
\tag{1}
$$

The proof uses a new auxiliary conjugate operator. Smooth the bounded correction along the unfiltered geometric flow, insert compact Hamiltonian-energy factors, and add it to $G_4$. Its commutator differs arbitrarily little from the original current on the required energy plateau, so the compact-error positive estimate survives. Bounded-perturbation resolvent algebra gives genuine $C^2$ regularity for the auxiliary generator. Møller–Westrich's eigenvector regularity theorem then gives (1). The Hamiltonian is unchanged, and no stronger spatial moment is assumed.

Let $\Pi$ contain all parent eigenspaces in a fixed nonthreshold neighborhood $J$ of a compact set $I$. Its rank is finite by the established first-moment theorem. Equation (1) makes $A_{4,U}\Pi$ bounded, so compression by $1-\Pi$ changes the conjugate operator by a bounded finite-rank term. The original doubly localized Dini condition survives this compression. Consequently, for every $s>1/2$,

$$
\boxed{
\sup_{\lambda\in I,\ 0<|\eta|\le1}
\left\|
\rho^{-s}(1-\Pi)(H_4-\lambda-i\eta)^{-1}
(1-\Pi)\rho^{-s}
\right\|<\infty.
}
\tag{2}
$$

The reduced boundary values are norm continuous through the parent eigenvalues in $I$. Equivalently, subtract their exact finite-rank poles before taking the physical weighted boundary value. Neither a current-square domain for the eigenvectors nor preservation of the full position domain by $\Pi$ is needed.

Cluster-threshold estimates and constants uniform in a growing energy ceiling remain open. The point-removal argument is algebraically rank-independent, but a rank-five application still needs the actual geometric and cut-embedding estimates. In particular, the simultaneous fixed-map refinement compatibility in the $4+1$ collar is not supplied by this smoothing. A nonthreshold total energy also need not put the SU(4) child's energy away from its own thresholds.

Derivation: [SU(4) nonthreshold point removal](../work/su4-nonthreshold-point-removal.md). The external eigenvector theorem is [Møller–Westrich, Theorem 1.6 and §6](https://arxiv.org/pdf/1006.0410v2).

## Logarithmic classical escape

Retain the exact four-coordinate system and assume that the child coordinates stay bounded, the transverse coordinate is nontrivial, and the separation $e(t)$ tends to infinity. With $s=e'$ and the existing nonnegative terminal energy $Q=A+s^2/2$, the new bounds are

$$
\boxed{
Q(t)\le C\frac{s(t)}{e(t)}\exp(-ce(t)),
\qquad
0<e'(t)\le \frac{C}{e(t)}\exp(-ce(t)).
}
\tag{3}
$$

Hence

$$
e(t)\exp(ce(t))\le C(1+t),
\qquad e(t)=O(\log t).
\tag{4}
$$

This is a controlled finite-order optimization. The corrected-energy coefficients are differential polynomials in the autonomous child field with bounds $C_0C_1^j(2j)!$ on a fixed complex neighborhood. Choose the truncation order proportional to the separation at a starting time and keep it fixed on the entire subsequent tail. The frozen residual is exponentially small with constants independent of that order. The actual child feedback enters through only finitely many derivatives and is absorbed by the exact radial concavity identity and an integrable factor. No convergent infinite multiplier series or complex strip for the full fast trajectory is assumed.

For the symmetric child $v=\pm d$, the internal quartic oscillator approaches a definite periodic orbit with a limiting phase. An exact time change removes the possibly nonintegrable accumulated phase error. The transverse equation becomes

$$
U_{\tau\tau}
+\left[
3E(\tau)^2+
2a_\infty^2\operatorname{cn}^2(2a_\infty\tau\mid1/2)
+\mathcal V(\tau)
\right]U=0,
\qquad \mathcal V\in L^1(d\tau),
\tag{5}
$$

where $E$ remains monotone and unbounded under the hypothetical escaping-end assumption. The exact transformed radial feedback is retained. For a general bounded child, the proof gives a compact invariant terminal set and uniform virial averages, rather than a periodic phase limit.

The remaining issue is passage through infinitely many shrinking parametric gaps as $E$ increases. An integrable remainder does not by itself preserve nonzero oscillatory action through all such gaps. Logarithmic or slower escape is not excluded.

Derivation: [terminal child dynamics](../work/anisotropic-terminal-child-dynamics.md).

## Axial transverse instability

The axial zero-charge shear–spin-one family has an invariant magnetic-weight-zero spin-three pair. In its natural time coordinate the actual equation is

$$
y''+
\left[\lambda q(\theta)^2+
\epsilon q(\rho\theta+\phi)^2\right]y=0,
\qquad
q''=-2q^3,\quad q(0)=1,\ q'(0)=0,
\tag{6}
$$

where

$$
\lambda=\frac{72\mu^2}{5\kappa},
\qquad
\epsilon=\frac{16\mu}{175\kappa}\sqrt{\frac{75\kappa}{16}}.
$$

This pair survives the physical linearized moment constraint. The two occupied oscillator phases are arbitrary.

An explicit supersolution gives a quantitative gap for the periodic reference operator $-\partial_\theta^2-\lambda q^2$. On the interval from the maximum of $q$ to its first zero, the Neumann–Dirichlet trial function $q$ puts the lower antiperiodic edge below $-1/5$. The Dirichlet–Neumann supersolution

$$
w=-q'(1-q^2/10)
$$

puts the upper edge at or above $1/5$ by an exact ground-state transform. The accepted coefficient intervals give $\epsilon\le23/210$. Thus the complete two-frequency scalar operator obeys

$$
\boxed{
\operatorname{dist}
\left(0,\sigma\!\left[
-\partial_\theta^2-\lambda q(\theta)^2
-\epsilon q(\rho\theta+\phi)^2
\right]\right)
\ge\frac{19}{210}.
}
\tag{7}
$$

The scalar resolvent-to-dichotomy theorem gives a uniform stable and unstable pair for every relative phase, with no irrationality assumption on $\rho$. This is parametric instability of the actual variational dynamics despite its instantaneous restoring sign. It excludes a continuous uniformly positive invariant Gaussian covariance on the compact torus. Equation (7) concerns an auxiliary time operator and must not be mistaken for a quantum BFSS gap.

Derivation: [axial uniform hyperbolicity](../work/spectator-axial-uniform-hyperbolicity.md).

## Circular transverse certificate

The circular zero-charge family has a separate exact spin-three subsystem of three coordinates and three velocities, selected by reflection parity. Its coefficient depends only on the frequency ratio $\rho$ and the two phases. Although its instantaneous stiffness is positive, a certified indefinite quadratic form proves uniform parametric growth.

For the exact six-dimensional first-order coefficient matrix $\mathcal A_\rho(\theta,\psi)$, the saved rational-decimal trigonometric matrix $Q(\theta,\psi)$ satisfies

$$
\boxed{
(\partial_\theta+\rho\partial_\psi)Q
+(\mathcal A_\rho-\tfrac15I)^{\mathsf T}Q
+Q(\mathcal A_\rho-\tfrac15I)
\ge\frac{49}{100}I,\qquad
\|Q\|<32.
}
\tag{8}
$$

The certificate covers the full accepted parameter enclosure $\rho\in[0.60936,0.60956]$ and every point of the phase torus. Exact rational arithmetic gives inertia $(1,5)$ at one phase. Strict positivity in (8), phase recurrence, and continuity preserve this inertia everywhere. Its positive cone is forward invariant, and solutions in that cone have an exponential norm lower bound with rate at least

$$
\frac15+\frac{49}{6400}=\frac{1329}{6400}
\tag{9}
$$

per unit shear angle. This conclusion concerns actual infinite-time dynamics, rather than a finite-time QR rate.

The proof computation uses 80-bit Arb arithmetic on eight rational parameter bands. Interval LDL certifies positivity at $128^2$ phase vertices per band; Fourier second-derivative bounds control the intervening squares, with interpolation error below $0.0071$. The displayed $0.49$ margin is a valid rounded global bound. The numerical optimizer that proposed $Q$ is not proof evidence. Its rounded exact coefficients, the successful validator, and the selected output are preserved; the path-adjusted archival copy was not separately rerun.

This cone does not establish a residual floor for the complete 45-coordinate quantum normal operator. Full quantum transport and the inherited minimal domain remain separate.

Derivation: [circular cocycle](../work/spectator-circular-cocycle.md). Certificate: [exact coefficient data](../work/spectator-circular-cone-certificate.json), [validator](../work/spectator-circular-cone-validate.py), and [validation record](../work/spectator-circular-cone-validation.txt).

## Axial quantum consequence

The analytic axial dichotomy has a local quantum consequence for the entire coefficient fiber. Let $M_A$ be the compact rotation saturation of the fixed-amplitude axial torus. For normalized vectors in the inherited minimal domain satisfying rapid full phase-space localization in an $O(\delta)$ neighborhood of $M_A$,

$$
\delta=h^\beta,\qquad \frac13<\beta<\frac12,
\qquad
\|(I-\Psi_h)v_h\|=O(h^\infty),
\tag{10}
$$

the new bound is

$$
\boxed{
\|(P_h-\varepsilon h^{4/3})v_h\|
\ge c_{A,\beta}h^{2-2\beta}.
}
\tag{11}
$$

Since $2-2\beta<4/3$, this excludes the required $o(h^{4/3})$ residual within those tubes. It applies to non-Gaussian states as well, retains all 45 coordinates and the full Clifford term, and respects the inherited symmetry. For example, $\beta=5/12$ gives a scaled residual floor $ch^{7/6}$.

The escape observable is constructed from a fixed finite-time integral of the hyperbolic pair's forward and backward norm. It is smooth without needing regularity of the stable and unstable bundles. Canonical uncertainty gives a positive $ch$ term in its commutator divided by $h$. The cubic, Clifford and Weyl remainders are bounded by $C(\delta^3+h\delta+h^2/\delta+h^2)=o(h)$, while the observable has norm $O(\delta^2)$. The residual pairing gives (11).

The compact saturation removes the fixed-axis symmetry restriction. A bounded phase-space observable permits passage to the actual minimal graph closure; no self-adjoint extension at normal infinity is used. The strong localization in (10) is essential. Merely small exterior mass, broader transverse profiles and other invariant sets are not excluded.

Derivation: [axial quantum tube](../work/spectator-axial-quantum-tube.md).

## Compatible incoming observation

The actual squeezed/Hermite source, endpoint map, all four outgoing histories and completed binary detector remain unchanged. A compatible order-two incoming frame is constructed independently from the physical coupled normal root and both Cauchy rows. Its safe phase plateau contains the actual squeezed source. This enlarges the source projector relative to the old fixed-lobe frame; the two rows are not identified.

Let $\alpha_h$ be the unchanged normalized outgoing detector coefficient and $A_{\mathrm{sq},2}$ this compatible incoming row. With $b_h$ the coefficient extracted from the actual source's local stationary family and $G_{\mathrm{sq},2}$ its complete matrix Gram, the result is the bounded ordered spectral observation

$$
\boxed{
\begin{aligned}
\mathcal L_h
&=\sqrt{2\pi h}\int
\langle A_{\mathrm{sq},2}(E)\alpha_h(E),
G_{\mathrm{sq},2}(E)b_h(E)\rangle\,dE\\
&=c_hh^{25/6}+O(h^{67/16})+O(h^{9/2}),
\qquad |c_h|\ge c>0.
\end{aligned}
}
\tag{12}
$$

The complementary incoming pair is now $O(h^{9/2})$. The proof uses the full Gram projector: right source-coordinate transport, including its energy action, cancels from the physical range projector. The differentiated endpoint term is retained in the lower row. A local temporal kernel estimate then isolates the original incoming passage, including its endcaps.

The actual preparation discrepancy remains $O(h^3)$; it is not silently promoted to a higher-order error. Its phase is separated from the primary backward branch, and its pairing with the emitted branch of size $O(h^{3/2})$ gives the required $O(h^{9/2})$ bound. An extra finite source jet gives a local stationary correction of size $h^{187/32}$ in the scaled one-energy-derivative graph, whose generic spectral boundary cost is $h^{155/32}$ and is smaller than the required error.

Equation (12) is meaningful without a global square-integrable trace theorem. A coefficient $L^2_E$ lower bound follows only in a stationary realization that additionally has that square-integrability. The unconditional statement here is the nonzero bounded ordered observation.

This concerns $A_{\mathrm{sq},2}\alpha_h$. It does not establish $A_{\mathrm{sq},2}\beta_h\ne0$ for the stationary cap diagonal from batch 054: a nonzero overlap between $\alpha_h$ and $\beta_h$ does not identify their images under another operator. Complementary-cap interference, exact core matching and whole-kernel radiation injectivity remain.

Derivation: [binary incoming complement transfer](../work/binary-incoming-complement-transfer.md).

## Continuation

The exact target remains an unbounded sequence of physical eigenstates at every fixed rank, or a boundedness theorem for the entire positive point spectrum at one rank. The present results do not supply either outcome.

The binary route now needs the actual stationary matching product or a radiation margin on the complete core kernel. The direct confinement-penalty route still needs a strict lower certificate or a uniformly tight fixed-energy trial sequence. The quartic route must handle broader states or complementary mass beyond the new axial tube, and the circular cone still needs a quantum realization. SU(4) cluster thresholds, rank-five compatible geometry and increasing-energy bounds remain separate analytic obligations. The classical symmetric-child problem has been reduced to the drifting Lamé passage with its exact feedback retained.

These are distinct remaining requirements. A bright prepared observation, a reduced resolvent theorem, a local residual floor and a scalar growing cone are not replaced by a claim about true BFSS point eigenstates.

## Record and validation

The new circle reduction has preserved exact symbolic sources and output. Its rational-decimal cone certificate was successfully checked by interval arithmetic over all phases and the complete parameter enclosure. The archived validator changes only the certificate path lookup; it was not rerun after that path change. A separate exact rational check confirms symmetry of all thirteen $6\times6$ coefficient matrices, as required by the interval factorization.

The six research notes, this report and the updated status form the written checkpoint. All fifteen changed artifacts passed the scoped publication checks: eight Markdown documents, three Python sources, three text outputs and one JSON certificate. The checks cover local links and anchors, equation tags and environments, display delimiters, whitespace, final newlines and control characters, together with Python syntax and JSON parsing. Final summary edits are checked separately while the other artifact hashes are held fixed. The certificate computation supplies mathematical evidence for its stated inequality; the publication checks do not constitute independent mathematical review. No unchanged coefficient certificate, previous trajectory or old research proof was rerun.

The original all-rank positive-point-spectrum assertion remains unresolved and the exploration goal remains active.
