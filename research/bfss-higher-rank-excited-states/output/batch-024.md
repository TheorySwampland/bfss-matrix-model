# Twenty-fourth exploration batch

Date: 2026-10-14. The root [ENTRY](../ENTRY.md) was read in full on continuing the active exploration. The objective remains unbounded positive point spectrum at every fixed rank $N\ge3$. **The assertion remains unresolved.** This batch establishes a local transition law for prepared full-space SU(3) BFSS packets and resolves the complete decorated first-derivative kernel. It constructs no new-rank positive eigenvalue and gives no spectral counterexample. The deductions await independent review.

## Actual crossing packet

The [quadratic crossing wavepacket theorem](../work/quadratic-crossing-wavepacket.md) proves the transition directly for a finite-band matrix Schrödinger PDE. It retains exact propagation in every diagonal block, including its internal matrix and momentum-dependent subprincipal terms. Within the retained quadratic cluster, the contact principal energies and their full spatial gradients agree, every cross-block order-$h$ symbol vanishes, and the principal gaps have nonzero quadratic coefficients $\kappa_{jk}$. Persistent multiplicities belong inside the blocks.

Let $b_{jk}$ be the first Hamilton-ray derivative of the cross-block symbol at the contact, and set

$$
\mathcal B_{jk}=3^{1/6}\Gamma(2/3)
\operatorname{sgn}(\kappa_{jk})|\kappa_{jk}|^{-2/3}b_{jk},
\qquad \mathcal B_{jj}=0.
$$

The resulting matrix is anti-Hermitian. For a normalized Schwartz packet of width $\sqrt h$, exact diagonal reference propagation $D_h$, and $\rho=h^{3/10}$, the interaction-picture passage satisfies

$$
\left\|D_h(0,\rho)U_h(\rho,-\rho)D_h(-\rho,0)\Phi_h
-\Phi_h(I+h^{2/3}\mathcal B)\right\|
\le Ch^{7/10}.
$$

The norm includes the whole outgoing block. Thus a unit source polarization $a$ in block $k$ has probability

$$
h^{4/3}\|\mathcal B_{jk}a\|^2+o(h^{4/3})
$$

in a distinct outgoing block $j$. The coefficient can vanish for particular polarizations. No uniform lower bound on the entire source space is inferred.

The proof controls ordered position and momentum moments of the exact packets, compares distinct block flows after removing their scalar relative phase, and bounds the coupled Dyson remainder. It keeps the packet spreading and outgoing principal flows. Uniformly separated external bands are removed by a local order-$h$ unitary before the small first-action estimate is used. All bands coincident at the event remain in the retained event cluster.

After the leading rootwise identification, the nonlinear change from the fixed-axis spectral slice to the intrinsic tube frame has the form $I+hS+O(h^2)$ on the required finite-occupation and bounded-phase packet graphs. Its change to a cross-block coefficient is $\delta_{jk}S_{jk}$. Since both $\delta_{jk}$ and its differential vanish at the contact, the first ray derivative is unchanged. The leading rootwise frame connection cannot supply the three-root occupation change. This identifies the previously computed actual coefficient in the intrinsic packet equation.

## Full-space propagation

The [interior propagation theorem](../work/regular-tube-interior-propagation.md) removes the artificial tube boundary for these prepared packets. For the scaled actual operator

$$
\mathbb H_h=H_N/L=-\frac{h^2}{2}\Delta+h^{-2}V_4+V_F,
\qquad h=L^{-3/2},
$$

wave functional calculus compares full-space and Dirichlet evolution, with their exact energy filters, to every power of $h$ on a fixed sufficiently short interval. The wave equation has speed at most $h$; the Schrödinger group is not asserted to have finite propagation speed. Fourier integration by parts controls the wave-time tail beyond the interior collar.

An explicit second-residual estimate gives an $O(h)$ full-band energy tail for the constructed packets. Combining this with the preceding actual compression and dressed-tube comparisons gives a full-space-to-Taylor error $O(h)$. Therefore the quadratic packet law above holds for the actual normalized SU(3) BFSS Hamiltonian on the prepared shrinking crossing interval, with the same $O(h^{7/10})$ remainder. It retains the full neutral and Cartan Clifford fiber. It does not place the packet in a prescribed fixed parent Spin(9) representation.

A separate form-graph argument gives full-space-to-model error $C_T(h+\epsilon_h)$ on a longer fixed interval, where $\epsilon_h$ is the explicit position-and-first-momentum tail of the model packet in the boundary collar. This supplies a continuation criterion, not unconditional propagation through a collision or an arbitrary long interval.

With $L$ proportional to physical energy, the nonzero selected conversion amplitude is of order $E^{-1}$ and its probability is of order $E^{-2}$. This is now a constructed physical packet statement. It is not a radiation width or an eigenstate estimate.

## Simple contact and occupation support

The [simple crossing packet calculation](../work/simple-crossing-wavepacket.md) proves an $O(h^{4/5})$ norm bound for deleting linearly vanishing simple-contact entries on the same interval. It allows different principal gradients and independent gap and coupling directions. Inner-layer absolute estimates and an outer operator commutator identity establish the PDE result. An exact affine comparison also resolves the apparent larger contribution from packet displacement; its first-Born norm is of order $h$.

For the BFSS event, an exact support rule gives a stronger simplification. Every first-order coefficient changes root occupation by zero, by two units on one root, or by one unit on each of the three roots. This includes Gauss-spin, three-root Yukawa, slow-momentum and Berry terms, with every Clifford decoration. Consequently the exceptional single-short-root occupations at equal spacing or other integer length ratios have identically zero direct order-$h$ coupling to the triangle, long-pair and double-short-pair occupations. They remain in the event cluster but do not change its leading quadratic transition. No division by an exceptional vanishing gap is used.

## Complete decorated kernel

The [decorated vertex](../work/decorated-yukawa-vertex.md) computes the missing fermion-input blocks of the first bend derivative. The longitudinal Gauss-spin kinetic term is essential. Including it gives, for either circulation, an even splitting map from a one-quantum root superspace $U=8_B\oplus8_F$ to two short-root superspaces, with

$$
K_\pm^*K_\pm=\lambda I_{16},
\qquad \lambda=\frac{(a+b)^3}{2a^3b^3}.
$$

It also gives the exact graded Clifford Ward identity. The [integer certificate](../work/decorated-yukawa-vertex.py) verifies the scalar Gram and all eight Ward components in both chiralities after clearing square-root denominators. The identities have homogeneous degree at most four, so five exact rational-ratio checks prove all coefficients by polynomial interpolation. No full triangle–Cartan Fock matrix is allocated.

The [complete kernel calculation](../work/decorated-crossing-kernel.md) then resolves the derivative from both triangle orientations to the long-pair and double-short-pair outputs. With $W_\pm=U_\pm\widehat\otimes U_\pm$, write a triangle source as $(A,B)\in(W_+\widehat\otimes U_-)\oplus(U_+\widehat\otimes W_-)$. Its double-short-pair derivative is

$$
L_D(A,B)=(I\otimes K_-)A+(K_+\otimes I)B.
$$

The complete common kernel is exactly

$$
\psi_C=\bigl((K_+\otimes I)C,-(I\otimes K_-)C\bigr).
$$

It has fast dimension $256$, tensored with the full Cartan Clifford module, for every $a,b>0$. The long-pair derivative also vanishes on this kernel, so the common kernel is unchanged. The earlier injectivity on purely bosonic sources at unequal spacing therefore does not extend to arbitrary decorated input.

The [internal crossing algebra](../work/internal-crossing-algebra.md) proves the exact identity

$$
\|L_DY_T\psi\|^2
=\frac{2(a+b)^2(a^2+ab+b^2)}{a^4b^4}\|\psi\|^2,
\qquad \psi\in\ker L_D,
$$

where $Y_T$ is the actual collinear internal Cartan–root Yukawa operator. At $a=b=1$ the coefficient is $24$. No nonzero subspace of the derivative kernel is invariant under this operator. The proof uses the collective and relative root Clifford generators and retains arbitrary entanglement with Cartan variables.

This finite-fiber identity does not give the next passage coefficient for derivative-dark input. Internal rotation first supplies a term proportional to $t^2LY_T\psi$, but the centered cubic-phase integral of $t^2$ has zero stationary contribution. The full covariant generator, higher Taylor terms and paths with multiple transitions must be resolved before a surviving coefficient or width can be asserted.

## Collision-free comparison geometry

The [exact pair construction](../work/collision-free-pair-geometry.md) supplies a new outgoing scalar graph trajectory with zero total angular momentum. In orthonormal Jacobi coordinates its data are

$$
q_0=-e,\quad p_{q,0}=\eta/4,
\qquad y_0=e/4,\quad p_{y,0}=3e+\eta,
\qquad e\perp\eta.
$$

The internal and external angular tensors cancel. Nonzero internal angular momentum keeps the confining pair radius in a compact annulus, while $y(t)=(1/4+3t)e+t\eta$ escapes. Elementary force and radius bounds exclude both possible spectator collisions. Every color separation therefore has a uniform positive lower bound for all forward time, and the graph reaches every prescribed thin $2+1$ cone.

At the initial unequal-spacing Euler event there are only the three generic resonant occupations. The local incoming triangle trajectory exists exactly, has the same conserved data, and has quadratic triangle–pair gap coefficient $867\sqrt2/416>0$ with nonzero coupling derivative. No numerical periodic-orbit premise is used. This datum avoids the internal collision of the earlier symmetric pilot; it does not identify the scalar pair graph with the actual interacting SU(2) channel or prove that the incoming trajectory is trapped.

## Record and continuation

The exact integer vertex certificate passed. A targeted symbolic check also passed the pair geometry's energy, separation inequalities and quadratic-gap coefficient. Thirteen changed Markdown files and the new Python utility passed source checks for local link targets and heading anchors, equation tags, display delimiters, whitespace, control characters and Python syntax. These checks are not an independent mathematical review. Research writes remain inside this unit and temporary locations; concurrent partner work is excluded.

The local prepared-packet reduction and its artificial-boundary removal are now established. The next unresolved transport issue is the first surviving passage on the complete decorated cancellation kernel and its behavior under the full covariant internal dynamics. A collision-free scalar branch is available for a finite-segment comparison toward a proper binary channel, but further contacts, interference, actual channel matching and radiation remain open. The final spectral criterion is still $\ker A_E\cap\ker T_E$. The original exploration goal remains active.
