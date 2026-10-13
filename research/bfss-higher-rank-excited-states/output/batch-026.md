# Twenty-sixth exploration batch

Date: 2026-10-14. The root [ENTRY](../ENTRY.md) was read in full on continuing the active exploration. The objective remains to determine whether positive point spectrum is unbounded at every fixed rank $N\ge3$. **The assertion remains unresolved.** This batch identifies which frozen cancellations survive geometric variation, computes a selected actual second-order coupling and its cancelling contact jet, and supplies the precision and endpoint convention needed for a smaller passage calculation. The selected bosonic order-$h^{4/3}$ invariant coefficient cancels despite its nonzero canonical second-order entry. The new deductions await independent review.

## Long-pair observation

The [moving-bend algebra](../work/moving-bend-channel-algebra.md) resolves the common kernel of the previously known mixed-bend, two-Yukawa observations at equal spacing. On the initial decorated derivative-dark triangle

$$
\psi_C^{(u)}=((K_{+,u}\otimes I)C,-(I\otimes K_{-,u})C),
\qquad \|\psi_C^{(u)}\|^2=2\lambda\|C\|^2,
$$

the seven transverse observations leave exactly two relative Cartan singlets. The generated rotation algebra is a reflection-twisted diagonal $\mathfrak{so}(8)$; the reflection exchanges the two physical half-spinor chiralities. Its two invariants are one vector intertwiner and one spinor intertwiner. With collective spectators the coefficient kernel has dimension $2\cdot256^2$.

One explicit repeated transition removes both. For mutually orthonormal $u,v,w$, the word

$$
\mathcal B C=P_P\mathcal V_u\mathcal V_wY^2\mathcal V_v\psi_C^{(u)}
=-\frac{\lambda^2}{s}
[\Omega_+(w,v)\otimes I-I\otimes\Omega_-(w,v)]C
$$

passes through the double-short-pair occupation. On the residual two-singlet space its norm is exactly

$$
\|\mathcal B C\|^2=\frac{16\lambda^4c^2}{s^2}\|C\|^2.
$$

The coefficient is $9216$ at unit spacing. Hence the finite observation family is injective on every initial vector $\psi_C^{(u)}$. A single coherent physical trajectory need not realize these independently selected words with nonzero uncanceled amplitudes; this is a coefficient-algebra result.

There is also an explicit obstruction to extending it to the entire triangle fiber. Each orientation has a short-sector $\mathbf{35}_S=\operatorname{Sym}^2_0(S)$ annihilated by every merging vertex and by the relative Yukawa term. After removing the collective spectator, the one-orientation space has dimension $272$. Tensoring either protected short sector with the other complete factor gives an invariant subspace of relative dimension $17815$, with triangle intersection dimension $1120$. It is orthogonal to every $\psi_C^{(u)}$. Thus the complete all-bend frozen model still has states invisible to the long-pair channel.

## Aspect-ratio transport

The [aspect-ratio calculation](../work/aspect-ratio-crossing-transport.md), with supporting [vertex differentiation](../work/aspect-ratio-vertex.md) and [Clifford rotation](../work/aspect-ratio-clifford-rotation.md), gives the exact geometric dependence of the actual splitting tensor. Set

$$
\theta=\arctan\sqrt{b/a},\qquad
F_\eta=K_\eta/\sqrt\lambda,\qquad
G=\frac12\sum_Aq_A^{(1)}q_A^{(2)}.
$$

Then $\partial_\theta F_\eta=-GF_\eta$ and $F_\eta(\theta)=e^{-\theta G}F_\eta(0)$. The complete active connection vanishes: $F_\eta^*\partial_\theta F_\nu=0$ for every pair of bends. Nevertheless its image moves normally. The all-bend normal derivative has squared singular values $16,9,4,1,0$ with multiplicities $1,8,28,56,35$; its kernel is the bosonic symmetric traceless source–bend tensor.

Exact overlaps at different aspect ratios yield a second-order long-pair observation when the final bend differs from the initial bend. For the same bend the first possible observation is fourth order, with source-sector coefficients $32,8,11$ on the bosonic parallel line, bosonic perpendicular space and fermionic space. These are geometric coefficient jets, not passage amplitudes.

The same calculation proves a surviving cancellation. At one fixed bend, the Yukawa-free model with arbitrary positive $a(q),b(q)$ and a common scalar slow differential operator still has matched scalar-chain sectors of auxiliary dimensions $4,4,5$. Their antisymmetric auxiliary states have zero long-pair output for all times. The source coefficient dimension is $1^2+7^2+8^2=114$, before the Cartan factor. Zero active connection therefore does not freeze the whole active image, while aspect motion alone does not remove all protected states.

## Actual second coefficient

The [selected second-order vertex](../work/second-order-crossing-vertex.md) uses a specified fixed-axis oscillator frame and canonical off-resonant normal form. At $a=b=1$, with middle displacement $z\eta$ and $\dot z=\nu$, the complete decorated dark source with bosonic long coefficient $C$ satisfies

$$
\Pi_{P,BB}H_2^{\mathrm{eff}}\psi_C
=\frac{i\nu}{4}(p_\eta\otimes I-I\otimes p_\eta)C.
$$

Its fast rank is $14$ on the $64$-dimensional bosonic coefficient space. For $C=\eta\otimes f\otimes\sigma$, $f\perp\eta$, the normalized selected matrix element is $i\nu/(8\sqrt2)$.

The virtual Yukawa–Berry term is necessary. The direct bosonic contraction is $i\nu(3I/2+3p_\eta/4)$, while the two-fast-fermion part of the decorated source contributes $i\nu(I-p_\eta)$ through the virtual complement. Their scalar terms cancel between the orientations and give the stated difference of projections. Omitting that virtual term would change both its sign and magnitude.

The arbitrary Cartan coefficient $\sigma$ can be chosen in each of the three matched classes protected by the equal-spacing, fixed-bend frozen Yukawa model. Thus the selected actual coefficient breaks invariance of each entire matched class, while leaving a substantial kernel. It is not separately invariant under order-$h$ changes of frame within the resonant cluster.

## Second-order dynamical precision

The [second-order band dressing](../work/second-order-band-dressing.md) constructs the actual virtual correction without substituting a spectral parameter into a stationary Schur complement. With retained and complementary operators $A,D$, mixed form $C$, and a strict energy margin below $D$, solve

$$
DX-XA=C\rho(A),\qquad \|D^{1/2}X\|=O(h).
$$

The bounded self-adjoint correction is

$$
K=-\frac12[(C\rho(A))^*X+X^*C\rho(A)]=O(h^2).
$$

The normalized graph $W=(I,-X)(1+X^*X)^{-1/2}$ is an exact isometry. Actual energy filtering gives a reconstruction with operator-domain defect $O(h^3)$ and fixed-time propagation error $O(h^2)$. The complete covariant second-order compression contains metric-square, shape/connection, Born–Huang, quartic and density-curvature contributions. Its remaining filtered error is $O(h^3)$.

For interior seeds, the new weighted commutator estimate $\|D^{1/2}[\zeta,X]\|=O(h^2)$ and fast-tail estimate $O(h^2)$ permit actual full-space comparison with the same $O(h^2)$ error before the fixed wave collar bound. The shrinking crossing window satisfies that bound. The theorem retains the $O(h)$ endpoint dressing and exact filters. Discarding them would lose the precision just obtained.

The [interior virtual-coefficient construction](../work/local-virtual-band-coefficient.md) now closes that weighted solution comparison. The complete first mixed symbol has a fixed finite occupation range. On that range solve $d_0x_1-x_1a_0=F$, $F=c_1\rho(a_0)$, and quantize with an interior cutoff and an exact right energy filter. Applying the actual tube operator to this finite oscillator input gives a residual $O(h^2)$. The gap-based Sylvester inverse then proves $\|D^{1/2}(\zeta X-X_{\rm app})\|=O(h^2)$ and

$$
\zeta K\zeta=h^2\operatorname{Op}_h(\zeta^2\kappa_2)+O(h^3),\qquad
\kappa_2=-\tfrac12(F^*x_1+x_1^*F).
$$

This is an actual interior operator comparison. It avoids a global perturbation estimate on the unbounded complement and retains the two-energy self-adjoint fiber denominators. It does not extend the local symbol statement to the artificial boundary or a growing occupation cutoff.

## Renormalized passage

The [finite-matrix passage theorem](../work/renormalized-dark-passage.md) identifies the combination to compute. After exact within-block first-order transport, write the gap and coupling on a derivative-dark source projection $\Pi$ as

$$
\delta_j(t)=\kappa_jt^2+\mu_jt^3+O(t^4),\qquad
C_{jk}(t)\Pi=A_{2,j}t^2+A_{3,j}t^3+O(t^4).
$$

The smooth quotient $F_j=C_{jk}\Pi/\delta_j$ yields the frame-invariant contact coefficient

$$
\mathcal R_j=\dot F_j(0)-iB_{jk}(0)\Pi
=\frac{A_{3,j}}{\kappa_j}
-\frac{\mu_jA_{2,j}}{\kappa_j^2}
-iB_{jk}(0)\Pi.
$$

Integration by parts displays a generally larger order-$h$ endpoint term. A smooth order-$h$ unitary cancels the first-order source coupling identically and incorporates that term into matched initial and final references. The resulting finite-matrix amplitude is

$$
c_0|\kappa_j|^{-1/3}h^{4/3}\mathcal R_j+O(h^{7/5}),
\qquad c_0=3^{-1/6}\Gamma(1/3),
$$

on the interval $[-h^{3/10},h^{3/10}]$. Its nonzero target probability would be of order $h^{8/3}$, with error $O(h^{41/15})$. The constant second-order vertex and the cubic first-order jet change together under a frame transformation; neither alone is a passage invariant.

This theorem is finite dimensional. The BFSS PDE still requires the corresponding spatial and momentum packet terms, full resonant transport and physical endpoint matching, using the now established interior virtual comparison. No nonzero BFSS long-pair passage or radiation lower bound has yet been inferred.

## Selected contact cancellation

The [actual selected contact calculation](../work/long-pair-dark-contact-coefficient.md) now evaluates the invariant combination for the bosonic example above, rather than leaving its cubic jet unspecified. On the symmetric bend ray put $r=\sqrt{1+z^2}$. The raw first-order long-pair coefficient on the fixed decorated dark source is

$$
\frac{z(1-r^{-1})}{2}(p_\eta\otimes I-I\otimes p_\eta)C.
$$

The principal gap is $\delta_{P-T}=2(1-r)$. Their exact quotient is $-z/(4r)$ times the same projection difference, so its contact derivative is $-\nu/4$ times that difference. Exact first-order internal transport does not change this selected cubic jet: the frozen first two Yukawa moments vanish, and the remaining single internal insertions have the wrong fast parity for the bosonic target. The symmetric principal-flow corrections preserve the cancellation.

Consequently the two contributions cancel:

$$
\Pi_{P,BB}\mathcal R\psi_C
=-\frac\nu4(p_\eta\otimes I-I\otimes p_\eta)C
+\frac\nu4(p_\eta\otimes I-I\otimes p_\eta)C=0.
$$

This holds for the selected bosonic source/output family, retaining arbitrary Cartan coefficients. The previously nonzero canonical $H_2$ example therefore does **not** furnish a nonzero invariant $h^{4/3}$ passage. It does not establish cancellation of every other output component, a full PDE coefficient or a later passage order. The endpoint-renormalized calculation removes a concrete false candidate for long-pair escape while preserving the actual coefficient and comparison theorems.

## Record and continuation

The new integer-arithmetic [aspect certificate](../work/aspect-ratio-vertex.py) passed for both chiralities and all bend/source columns; its polynomial degree bound makes the finite parameter check exact. The old decorated-vertex certificate was unchanged and was not rerun. A targeted check of the new finite-ODE signs, frame transformation and remainder exponents found no error. Thirteen changed Markdown files and the new Python utility passed publication checks for local links and anchors, equation tags, display delimiters, whitespace, control characters and Python syntax. A final blank line, two omitted source-level plus signs and an escaped control character were repaired. These checks do not constitute an independent mathematical review. Research writes remain inside this unit and temporary locations, excluding concurrent partner work.

The selected bosonic contact coefficient now cancels. The next calculation must address the remaining output polarizations or a later surviving order, together with the PDE packet terms and connection to an actual open binary channel. The explicit frozen short-sector protection must remain in any claim about all triangle states. None of these local results decides injectivity of the stationary radiation map on its matching kernel. The original point-spectrum assertion remains unresolved, and the exploration goal remains active.
