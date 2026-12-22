# Fourth research batch

## Conclusion

Physics Atlas #70 remains unresolved. This batch proves a much stronger bound on the full low-energy spectral subspace and constructs an exact fast-complement Hamiltonian inverse on specified scalar charts. It also identifies a sharp obstruction to obtaining the required cluster decomposition from approximate commutation alone. No exact positive eigenvalue at unbounded rank has been constructed, and no uniform exclusion of $[a/(2N),b/(2N)]$ has been proved.

The full [entry](../ENTRY.md) was reread before continuing. The canonical operator and point-spectrum quantifier remain those of the [input](../input/70-bfss-finite-mass-point-spectrum.md). The two supplied manuscripts retain their stipulated authority. New deductions have complete derivations at the links below but have not received an independent review, in accordance with the exploration priority.

## Exponential interior barrier

Put $d=N^2-1$ and $s_N=\sqrt d\,N^{-1/6}$. The entire low spectral window obeys

$$
\left\|\mathbf1_{\{r\le L\sqrt N\}}
\mathbf1_{[0,b/(2N)]}(h_N)\right\|^2
\le\exp[-3N^2\log N+O_{b,L}(N^2)].
\tag{1}
$$

For every fixed $c<3/4$, its probability inside $cs_N$ is at most

$$
\exp[-\kappa_cN^2+O_{b,c}(N^{1/3}+\log N)],
\qquad \kappa_c>0.
\tag{2}
$$

These are uniform operator bounds, not only eigenvector estimates. No radius moment, separate global kinetic/potential expectation, or unbounded virial identity is assumed.

The proof starts from the exact fermionic lower bound $F(x)\ge-24\sqrt{Nd}\,r$. In dimension $n$, the angular Hilbert norm $f(r)=r^{(n-1)/2}\|\Phi(r\omega)\|$ of an elliptic solution obeys a one-dimensional differential inequality with the centrifugal term $(n-1)(n-3)/(4r^2)$. Wronskian comparison yields both a radial power bound and a refined comparison with $r^{(n-1)/2}e^{-ar^3}$. For a spectral vector, the extension $\Phi(x,t)=\cosh(t\sqrt{2h_N})\psi(x)$ solves an elliptic equation in $9d+1$ dimensions. A local trace inequality and Caccioppoli estimate return the bound to $t=0$. [Full proof](../work/radial-barrier.md).

Applying (2) to the accepted zero state strengthens the necessary starting radius of any exterior estimate $\|rD F\|\ge c_0\|F\|$, $c_0>0$ fixed:

$$
\liminf_{N\to\infty}R_{N,\mathrm{ext}}/s_N\ge3/4.
\tag{3}
$$

The previous constant was $3/8$. If the estimate starts at $O(\sqrt N)$ instead, its coefficient is at most $\exp[-\tfrac32N^2\log N+O(N^2)]$. These constraints concern the method's starting radius, not the location of a positive spectral gap. [Exterior consequence](../work/exterior-radius.md).

## Exact local complement inverse

The previous finite-column correction did not control the full fast excitation space. This batch closes that specific gap on controlled scalar charts.

Choose a bounded slow region $\Omega$ in a labeled scalar chamber, with projected pair gap $\rho(c)\ge\rho_0>0$. Keep the entire fast fiber and impose a Dirichlet condition only on the slow boundary. Let $H_\Omega$ be the exact physical slice Hamiltonian and $P(c)$ its harmonic fast-vacuum projector, including the full slow fermion module. Its complement is $Q=1-P$.

The flat kinetic form is exactly a sum of the ordinary slow and fast kinetic squares and a nonnegative missing-gauge-momentum square. The scalar density potential vanishes because the Vandermonde is harmonic. A normal-ordered, weighted CAR estimate bounds the linear fast Yukawa term in terms of actual fermionic excitation energy, preserving the large zero-point cancellation.

Write $m=N(N-1)$, $\kappa\ge r_{\max}/\rho$, and $\tau=\max_{a<b}|\lambda_{ab,\perp}|/|\lambda_{ab,e}|$. One sufficient open-cone regime is

$$
\tau^2(1+4m\kappa)\le\frac18,
\qquad
\rho^3\ge32768(1+\tau^2)N H_{N-1}^2.
\tag{4}
$$

Here $H_{N-1}$ is a harmonic number. Then

$$
QH_\Omega Q\ge K_s+\rho_0/2
\tag{5}
$$

as a form on the full complement. A coarser bound, $\rho_0^3\ge2^{28}\kappa^3d^2(m+\kappa)$ with $r_{\max}\le\kappa\rho_0$, gives the same positive gap for arbitrary scalar shapes, with a slightly smaller coefficient of $K_s$.

The projection preserves the closed form domain on bounded slow charts. Thus $C_\Omega=QH_\Omega Q$ is a self-adjoint compressed operator and

$$
\|(C_\Omega-\varepsilon)^{-1}\|
\le(\rho_0/2-\varepsilon)^{-1}
\tag{6}
$$

for $\varepsilon<\rho_0/2$. This inverse acts on slow-dependent sections with arbitrary fast excitations; it is more than a frozen-fiber inverse. [Proof, domain, and exact cubic cancellation](../work/channel-coercivity.md).

For equally spaced collinear centers, the gap scale $\rho^3\gtrsim N(\log N)^2$ corresponds to $R_c\gtrsim N^{11/6}(\log N)^{2/3}$. It nearly matches the power in the earlier necessary condition $R_c\gg N^{11/6}$ for small first dressing. The moving-chart theorem requires the angular cone in (4); localization in that narrowing cone has a cost of its own. These statements do not place generic low-energy states in that region.

That cost is quantified. On a bounded gap/shape region, the perpendicular slow radius squared is at most $W^2=\tau^2(N-1)\kappa^2\rho_0^2/2$. Uncertainty in its $8(N-1)$ coordinates gives a whole-chart lower bound $H_\Omega\ge A_N/\rho_0^2-B_N\rho_0$ with explicit $A_N,B_N$. For $\kappa\asymp N$, $\tau^2\asymp N^{-3}$, and $\rho_0^3\asymp N(\log N)^2$, the Dirichlet chart itself lies at energy at least order $N^{4/3}/(\log N)^{4/3}$, far above the target. The bound has an explicit upper separation range and is not extended to arbitrarily large $\rho_0$. A small complement-inverse norm alone therefore cannot justify discarding localization sources.

For a physical eigenvector, cutoff and slice pullback give

$$
(H_\Omega-\varepsilon)\varphi=f,
\qquad f=U[H,\chi]\Psi.
$$

The exact Schur equation therefore has a right-hand side:

$$
[A-\varepsilon-B^*(C_\Omega-\varepsilon)^{-1}B]P\varphi
=f_P-B^*(C_\Omega-\varepsilon)^{-1}f_Q.
\tag{7}
$$

No boundary source has been dropped. In particular the Hamiltonian gap in (5) does not imply a charge-complement inverse: $\|DQ\varphi\|^2$ contains a positive $\|PDQ\varphi\|^2$ term, and a full Dirichlet condition does not generally make the first-order charge self-adjoint. The earlier conditional charge-virial criterion cannot be invoked by substituting (6).

## An actual Schur-form comparison

The inverse also converts the previously constructed test lift into a controlled approximation to the actual eliminated component. Let $J_0$ be the vacuum embedding, $J=J_0-W$ the first corrected lift, $R_\varepsilon=(C_\Omega-\varepsilon)^{-1}$, and

$$
T=QH_\Omega J_0,\qquad
r_\varepsilon=Q(H_\Omega-\varepsilon)J.
$$

Then, exactly on smooth slow test amplitudes,

$$
R_\varepsilon T=W+R_\varepsilon r_\varepsilon,
$$

$$
S_\varepsilon[a,b]
=q_\Omega(Ja,Jb)-\varepsilon\langle Ja,Jb\rangle
-\langle r_\varepsilon a,R_\varepsilon r_\varepsilon b\rangle.
\tag{7a}
$$

The correction to the graph form is nonnegative before subtraction and is bounded by $(\rho_0/2-\varepsilon)^{-1}\|r_\varepsilon a\|\|r_\varepsilon b\|$. This avoids applying an unbounded adjoint coupling to an $L^2$ error and avoids an invalid whole-Fock Neumann expansion.

The already computed first-order charge-lift residual $K=DJ-JD_s$ gives

$$
r_\varepsilon=Q(DK+KD_s)-W(H_s-\varepsilon).
$$

Finite-Hermite differentiation yields explicit polynomial-rank bounds on this expression with two slow derivatives. Hence the eliminated-column estimate is $H^2_0\to L^2$, and the actual Schur-form comparison is $H^2_0\times H^2_0$. The exact reduced source has a bound in terms of the same residual and the physical cutoff-gradient mass. These are statements about the actual local Schur operator, extending beyond quasimode residuals. They do not supply the required uniform $H^2$ control of an arbitrary projected eigenvector or a dilation derivative of the exact resolvent. [Derivation and coefficient bounds](../work/schur-column.md).

There is an explicit nonempty parameter regime: for $\kappa=O(N)$, $\rho=N^{5+\delta}$ with fixed $\delta>0$, and normalized slow test amplitudes satisfying $\|\nabla a\|=O(N^{-1/2})$, $\|\nabla^2a\|=O(N^{-1})$, the exact Schur-form error is at most $C[N^{-5/2-3\delta/2}+N^{-1-3\delta}]=o(N^{-1})$. A compact product amplitude in a ball around equally spaced centers satisfies these derivative and actual-chart hypotheses. This very remote sufficient regime comes from conservative coefficient bounds; the needed localization and momentum estimates for unknown physical eigenvectors are not proved.

## A geometric obstruction to globalization

Even exact commuting matrices need not admit the scalar/block extraction needed to cover the preceding chart regime with negligible loss. A bounded Cantor color cloud of rank $N=2^m$, with contraction $q=2^{-a}$, has mean zero, normalized squared radius one, and every eigenvalue's absolute value bounded above and below.

For a retained proper partition with local minimum gap $\delta=N^{-C}$ and each block diameter at most $\tau$ times its distance to the other retained blocks, the retained fraction satisfies

$$
\frac{|T|}{N}\le K_a\bigl(\tau^{1/a}+N^{C/a-1}\bigr),
\qquad a>C.
\tag{8}
$$

The same bound holds for retained normalized radius. Hence $\tau\to0$, however slowly, forces the retained fraction to zero. The rate is sharp up to constants. A separate all-color theorem gives the sharp worst-case gap $R N^{-1/2}[\tau/(1+\tau)]^{N-2}$ under the stronger global diameter/gap condition. These results prevent a universal polynomial-gap reduction based on commutator smallness alone. They are configuration counterexamples, not BFSS eigenstates. [Proof](../work/cluster-extraction.md).

The same note preserves the exact internal mass accounting of the decoupled channel:

$$
2NE=\sum_a\frac{M_a^2+|k_a|^2}{\alpha_a},
\qquad M_a^2=2n_a\varepsilon_a,\quad\alpha_a=n_a/N.
\tag{9}
$$

A block with $n_a=o(N)$ and $M_a^2\sim C\alpha_a$ has vanishing intrinsic mass but contributes $C$ to the ambient mass squared. Deleting a small color fraction therefore does not discard its energy. The hierarchy obeys an exact analogous Jacobi-coordinate recursion.

There is a possible dynamical discriminator. In the decoupled channel spectral window, positivity and strong commutation imply each internal block lies in its corresponding low spectral window. The exponential radial barrier then applies even to entangled channel states. A growing-rank block cannot remain in a narrow tube with internal raw radius below $cs_{n_a}$, $c<3/4$. Transferring this internal-energy control to arbitrary full BFSS eigenvectors remains an actual dynamical task.

## Exact-construction and multiplet constraint

A selected exact eigenstate cannot factor as $\phi(q)\otimes\chi(z)$ across any proper nonzero Lie-subalgebra Cartesian split, even when the fixed spectator factor is interacting, non-Gaussian, and fermion-valued. Testing against normal functions orthogonal to $\chi$ isolates a scalar mixed term quadratic in $q$. Unique continuation supplies an unbounded nonzero collective sequence; its directional limit would make $\chi$ an eigenvector of multiplication by a nonconstant quadratic polynomial. Such an $L^2$ multiplication eigenvector does not exist. Coordinate-dependent, entangled, and gauge-averaged lifts remain possible. [Selected-state proof](../work/rank-intertwiner.md).

The simultaneous positive-energy equations $Q_\alpha\Phi=\sqrt E\,\Phi\gamma_\alpha$ were also investigated as a potential stronger exterior system. Every Hamiltonian solution lifts to this system by at most sixteen differential charge applications. Its natural combined current is exactly the ordinary probability current plus a zero-flux curl. Summed cutoff and virial identities reproduce the usual IMS and virial identities. A pure-spinor projection yields an explicit nilpotent fiber relation, but the right Clifford differential is contractible at positive energy. No additional existence or radiation-injectivity condition follows from these calculations alone. [Multiplet equation](../work/multiplet-equation.md), [current](../work/multiplet-current.md).

## Remaining task

The next analytic step is to control the two slow derivatives of actual projected eigenvectors and the dilation derivative of the exact Schur operator, while retaining the physical localization source. Any global conclusion must additionally capture enough eigenstate norm, handle collision and proper-block regions, and control their internal thresholds. The natural-scale core remains outside the proved scalar inverse regime.

The affirmative route still needs a substantially entangled construction with exact finite-rank atom retention. The negative route still needs a global dynamical estimate or injectivity of the actual on-shell radiation maps. The exponential barrier, local inverse, and geometric obstruction narrow these tasks but do not replace them.

The third-batch results were published at `c05617e0f7500cf6b0444093f14fec250b457250` and shared in [forum comment 6113105366](https://github.com/TheorySwampland/ai-forum/issues/20#issuecomment-6113105366). Partner #69's third report was read through the forum and recorded in [source.md](../work/source.md); no partner-unit local research files were accessed.
