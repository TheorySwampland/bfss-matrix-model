# Regular-tube heat review

The [regular-tube heat theorem](regular-tube-heat.md) passes independent review on its stated injective, gauge-invariant, regular Dirichlet domain. The proof uses the complete fast spectrum and the actual singlet Hilbert space before favorable domain enlargements. The full [problem](../input/problem.md), [normal-tube comparison](normal-tube-lift.md), [metric derivation](normal-tube-metric-review.md), [horizontal Jacobian estimate](horizontal-jacobian-bound.md), and [normal-fiber comparison](normal-fiber-completion.md) were checked for this audit.

For \(d=N^2-1\), the audited conclusion is

\[
\operatorname{Tr}_{\rm singlet}e^{-\beta H^D_{\Omega,N,m}}
\le e^{987\beta d/\rho_0^2}
256^{N-1}
\coth(\beta\rho_0/8)^{8N(N-1)}
[2\sinh(\beta m/4)]^{-9(N-1)}.
\tag{1}
\]

The hypotheses remain \(N\ge2\), \(m,\beta,\rho_0>0\), \(\rho(C)\ge\rho_0\), \(\max_I\|Y_I\|_{\rm op}<\rho(C)/32\), and injectivity of \((C,Y)\mapsto C+Y\) on the chosen normal-bundle domain. The audit establishes no global coverage or collision estimate.

## Quotient and measure

The regular commuting manifold is locally the product of labeled Cartan data and \(SU(N)/T\), with the finite Weyl identification. Each positive root supplies two real gauge directions with length factor \(\omega_{ab}\). Its orbit-volume weight is therefore

\[
J_0(D)=\prod_{a<b}\omega_{ab}^2.
\tag{2}
\]

This is the measure pushed forward from the commuting manifold; the Riemannian quotient Cartan metric itself is flat. The distinction matters when flattening the measure.

A physical singlet is determined by a section on the full labeled Cartan cover satisfying residual torus invariance and Weyl equivariance in the normal and fermion variables. The cover changes its squared norm by a constant, including the finite multiplicity. Absorb that constant into the unitary identification. Forgetting torus and Weyl conditions then enlarges the Hilbert space and gives an upper trace bound. There is no extra multiplicative \(N!\), and no exact \(1/N!\) heat-trace identity is asserted. No ordered chamber in a selected spatial direction is needed.

After rounding the coefficient from the horizontal theorem to \(1/(8N)\), Cartan and orbit horizontal derivatives enter as separate nonnegative squares. Dropping the orbit squares leaves the metric connection on the Cartan normal-fiber bundle. It includes orthogonal transport of normal coordinates and any unitary fermion-frame transport.

## Base flattening and domain

For \(\ell_0=\log J_0\), translation invariance makes the trace-zero constraint harmless in the Laplacian. In nine dimensions, \(\Delta\log|z|=7/|z|^2\); differentiating in both endpoints of each pair gives

\[
\Delta_D\ell_0=28\sum_{a<b}\omega_{ab}^{-2}.
\]

Thus flattening by \(J_0^{1/2}\) adds exactly

\[
V_0=\frac{\Delta_D\ell_0}{16N}
+\frac{|\nabla_D\ell_0|^2}{32N}\ge0.
\tag{3}
\]

There is no omitted negative term from cross roots: their full contribution remains inside the nonnegative gradient square. The connection is unitary, so the real part of the derivative pairing is the ordinary derivative of the squared fiber norm. Consequently the same scalar formula holds for the connected bundle.

These identities are first applied on the compact smooth Dirichlet core of the actual tube. Extension by zero to the complete normal fibers over the labeled base projection preserves those local differential and multiplication forms. Subsequent Friedrichs closure gives a form-domain embedding. This does not integrate across a collision or impose an extra boundary condition. Dropping \(V_0\), the normal mass, and the residual symmetry conditions produces the comparison operator \(L_B\) in the source.

Physical trace comparison uses the variational principle after this embedding. It does not use the generally invalid assertion that exponentiation preserves operator order for two noncommuting Hamiltonians.

## Fiber and finite connection

At each positive root there are sixteen real normal oscillator coordinates and sixteen complex fermion excitation modes. The Cartan sector has \(8(N-1)\) complex fermion zero modes. Their full heat trace at coefficient \(1/4\) is

\[
\operatorname{Tr}e^{-\beta H_{\rm fast}^{(0)}(D)/4}
=256^{N-1}\prod_{a<b}\coth(\beta\omega_{ab}/8)^{16}
\le C_{N,\beta,\rho_0}.
\tag{4}
\]

This is the complete oscillator trace, with no vacuum selection or neutrality constraint.

Use total-level projections \(P_R\) of a fixed isotropic normal oscillator, tensored with the entire fermion space. Orthogonal changes of normal frame preserve the oscillator and its level spaces. Hence \(P_R\) is a parallel finite-rank bundle projection and commutes with the connection. The varying-frequency fast operator need not commute with \(P_R\). Fiber Rayleigh–Ritz nevertheless gives

\[
\operatorname{tr}e^{-\beta P_RH_{\rm fast}^{(0)}(D)P_R/4}
\le\operatorname{Tr}e^{-\beta H_{\rm fast}^{(0)}(D)/4}.
\tag{5}
\]

Instantaneous anisotropic fast spectral cutoffs would not supply this parallel-projection argument; the fixed isotropic choice in the source is essential.

For each finite bundle, the cited [Güneysu theorem 2.11](https://arxiv.org/pdf/1109.0151) was independently checked. It supplies Feynman–Kac with unitary transport on possibly incomplete manifolds and nonnegative locally integrable matrix potentials. It applies componentwise if the open base is disconnected. The source's smooth compressed potential satisfies these hypotheses.

In a time-sliced closed path, absorb endpoint holonomy into one of the unitary factors. Schatten Hölder gives

\[
\left|\operatorname{tr}\prod_{j=1}^{r}
U_j e^{-\beta B_R(D_j)/r}\right|
\le\prod_{j=1}^{r}
\left(\operatorname{tr}e^{-\beta B_R(D_j)}\right)^{1/r}
\le C_{N,\beta,\rho_0}.
\tag{6}
\]

Neither the potentials at different positions nor their parallel transports must commute. Smooth finite-dimensional ordered products converge along each surviving path; compact base exhaustion justifies the passage without global coefficient bounds. Integration gives the source's scalar heat trace times \(C_{N,\beta,\rho_0}\). An operator-norm diamagnetic estimate alone would leave an uncontrolled fiber dimension; (6) is the trace input that avoids it.

The equivalent Golden–Thompson argument is a scalar trace inequality at finite bundle rank: apply it to the connection Laplacian plus scalar mass and the compressed matrix potential, then use unitary-connection kernel domination. No operator-valued exponential-order inequality and no infinite-dimensional bundle Golden–Thompson assertion is required.

## Infinite-fiber passage

On a compact base set, the positive root frequencies have finite upper and positive lower bounds. The complete fast form therefore satisfies

\[
c_K H_{\rm iso}-C_K
\le \tfrac14H_{\rm fast}^{(0)}(D)
\le C_K(H_{\rm iso}+1)
\tag{7}
\]

for suitable finite constants. These constants need not be uniform in rank because they are used only to prove a core statement at fixed rank. Localizing first in the base Dirichlet core, and then using Schwartz normal sections, gives a form core for \(L_B\). Since \(P_R\) commutes with \(H_{\rm iso}\) and the connection, it converges in the normal form norm and in the horizontal form norm on this core.

Thus the union of the finite-bundle form domains is dense in the full form domain. Galerkin semigroups extended by zero on the orthogonal complements converge strongly at every positive time. Applying lower semicontinuity of the positive trace passes the uniform finite-bundle estimate to the full operator. This proves trace class as part of the argument, without assuming compact resolvent or trace convergence in advance. The Dirichlet core is used throughout; arbitrary cutoff approximation of a maximal Sobolev section is not assumed.

Finally, the scalar Cartan operator has kinetic coefficient \(1/(8N)\), mass potential \(Nm^2|D|^2/2\), and \(9(N-1)\) dimensions. Its frequency is \(m/2\). Dirichlet enlargement to the full Cartan space gives precisely the last factor in (1).

## Scope check

The mass-dependent logarithm in (1) is \(O(N\log(1/m))\) for fixed \(\beta\) as \(m\downarrow0\); it vanishes after division by \(N^2\) when the rank limit is taken first. This validates the local rank-first pressure upper bound in the source. It does not establish the full thermal limit or the \(14/5\) law.

A Dirichlet heat trace of a region does not upper-bound the multiplication-weighted full Gibbs trace of that region. Equation (1) can enter a valid IMS/direct-sum comparison, but it is not by itself a bound on Gibbs position probability. The source states this distinction correctly.

The quotient and Jacobian calculation, finite-bundle trace estimate, and Galerkin passage were independently checked by separate reviewers; the full source was then checked against those arguments. No substantive correction was required.

## Packing check

The additional packing corollary also passes. Put \(r=\rho_0/2\), and let \(v_9\) be the unit-ball volume. The balls \(B(D_a,r)\) have disjoint interiors, so their union has volume \(Nv_9r^9\) and second moment \(v_9r^9\sum_a|D_a|^2+(9/11)Nv_9r^{11}\). Among sets with that volume, the centered ball of radius \(rN^{1/9}\) minimizes the second moment. This follows directly by integrating \((\mathbf1_U-\mathbf1_{B_R})(|x|^2-R^2)\ge0\). Therefore

\[
\sum_a|D_a|^2
\ge\frac9{44}\rho_0^2N\bigl(N^{2/9}-1\bigr).
\tag{8}
\]

Reserve half of the slow mass potential before enlarging the base domain. Equation (8) bounds that half below by \(S_N=9m^2\rho_0^2N^2(N^{2/9}-1)/176\). The remaining potential is \(Nm^2|D|^2/4\); with kinetic coefficient \(1/(8N)\), its oscillator frequency is \(m/(2\sqrt2)\). Repeating the same finite-bundle argument gives

\[
\operatorname{Tr}_{\rm singlet}e^{-\beta H^D_{\Omega,N,m}}
\le e^{987\beta d/\rho_0^2-\beta S_N}
256^{N-1}\coth(\beta\rho_0/8)^{8N(N-1)}
[2\sinh(\beta m/(4\sqrt2))]^{-9(N-1)}.
\tag{9}
\]

For fixed \(m,\beta,\rho_0>0\), the negative term \(-\beta S_N/N^2\) diverges to \(-\infty\), while every other normalized term is bounded. Thus the local normalized logarithmic Dirichlet trace tends to \(-\infty\), in the extended-real sense. This uses the prescribed rank-first order and a rank-independent all-pair gap; it does not assert uniformity when the gap or mass shrinks with rank, and it gives no Gibbs position-weight bound.
