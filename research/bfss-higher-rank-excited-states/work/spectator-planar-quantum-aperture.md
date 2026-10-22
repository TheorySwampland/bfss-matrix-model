# Spectator planar quantum aperture

Date: 2026-10-22. Batch: 073. Status: an exact all-state aperture bound for the quadratic quantum flow along the planar-c ray, with a sharp squeezing scale. The calculation uses the actual shear indicial coefficients, but it is not a propagation theorem for the full nonlinear forty-five-coordinate operator. The [ENTRY](../ENTRY.md) was read fully.

The complete classical Hessian and canonical kinetic convention are in [planar-c escape](spectator-planar-c-escape.md), equations (1), (15)–(19). The radial blowup time and rotation parameters do not remove the three transverse shear pairs used below. These pairs are physical normal directions in the linearized problem. No claim that they constitute a reducing quantum subsystem of the full constrained operator is made.

## Canonical shear pair

Put \(u=T-t>0\), fix \(u_0>0\), and write \(r=u/u_0\le1\). A shear coordinate \(x\) has kinetic mass one. For the strongest axial shear, the actual quadratic variational equation and rescaled canonical variables are

$$
\ddot x=\frac{12}{u^2}x,\qquad
Q=ux,\qquad \Pi=u^2p_x,\qquad
[Q,\Pi]=i\hbar u^3.
\tag{1}
$$

In logarithmic time \(\tau=-\log u\), its rescaled roots are \(2,-5\). The other two growing shear directions have roots \(1,-4\). For either case let \(k=2\) or \(k=1\), respectively, and define

$$
U=\frac{\Pi+(k+2)Q}{2k+3},\qquad
W=\Pi-(k+1)Q.
\tag{2}
$$

These choices retain the canonical normalization:

$$
[U,W]=i\hbar u^3,\qquad
U(u)=r^{-k}U_0,\qquad
W(u)=r^{k+3}W_0,\qquad
[U_0,W_0]=i\epsilon_0,
\quad \epsilon_0=\hbar u_0^3.
\tag{3}
$$

For example, the axial formula is \(U=(\Pi+4Q)/7\), \(W=\Pi-3Q\). The off-axis formula is \(U=(\Pi+3Q)/5\), \(W=\Pi-2Q\). Thus the factor in the uncertainty relation is exactly \(\epsilon_0\), rather than an unspecified eigenvector normalization. The product of the two classical scale factors is \(r^3\), as required by the changing rescaled commutator.

Let \(\mathcal M_r\) denote the exact metaplectic evolution of this time-dependent quadratic bosonic Hamiltonian. In the formulas that follow, the Heisenberg pullback of the final \(U\) coordinate is the first evolution law in (3). The remaining linearized coordinates and the full finite Clifford fiber may be tensor factors throughout. The actual position-dependent Clifford term is outside this exact principal quadratic model and must be included in a separate full-operator propagation estimate.

## Spectral cap estimate

Take an initial cap in the conjugate coordinate and a final cap in the growing coordinate:

$$
P_b=\mathbf1_{[-b,b]}(W_0),\qquad
Q_a(u)=\mathbf1_{[-a,a]}(U\text{ at the final section}),
\qquad a,b>0.
\tag{4}
$$

Their exact transport norm is bounded by

$$
\boxed{
\|Q_a(u)\mathcal M_rP_b\|
\le\min\left\{1,
\left(\frac{2ab\,r^k}{\pi\epsilon_0}\right)^{1/2}
\right\}.
}
\tag{5}
$$

To prove this, pull the final projection back by \(\mathcal M_r\). It becomes \(\mathbf1_{[-ar^k,ar^k]}(U_0)\). In the \(U_0\) representation, \(W_0=-i\epsilon_0\partial_{U_0}\), with the usual constant Fourier normalization. For intervals \(I,J\), the one-pair Hilbert–Schmidt identity is

$$
\|\mathbf1_I(U_0)\mathbf1_J(W_0)\|_{\mathrm{HS}}^2
=\frac{|I|\,|J|}{2\pi\epsilon_0}.
\tag{6}
$$

The operator norm is bounded by both this Hilbert–Schmidt norm and one. Substituting the two interval lengths proves (5). On the full tensor product the operator norm is unchanged; an infinite ancillary fiber does not require its Hilbert–Schmidt norm to be finite. Entanglement or correlations with that fiber cannot enlarge (5).

The same argument handles smooth caps. For bounded square-integrable scalar profiles \(\phi,\chi\),

$$
\|\phi(U_0/A)\chi(W_0/b)\|
\le
\left(\frac{Ab}{2\pi\epsilon_0}\right)^{1/2}
\|\phi\|_2\|\chi\|_2,
\qquad A=ar^k.
\tag{7}
$$

There is also the elementary bound \(\|\phi\|_\infty\|\chi\|_\infty\). No covariance or finite-moment assumption is needed for either estimate.

For an arbitrary normalized input \(f\), let \(e_b=\|(1-P_b)f\|\). Equation (5) implies the explicit leakage-aware bound

$$
\|Q_a(u)\mathcal M_rf\|
\le
\min\left\{1,
\left(\frac{2ab\,r^k}{\pi\epsilon_0}\right)^{1/2}
\right\}+e_b.
\tag{8}
$$

In particular, if \(P_bf=f\) and a fraction \(p>0\) of its squared norm is required in the final cap, then necessarily

$$
\boxed{r^k\ge\frac{\pi\epsilon_0p}{2ab}.}
\tag{9}
$$

This statement covers every input state, including non-Gaussian and mixed states by linearity of the density-matrix expectation. It concerns transmission between the specified two caps; a claim about another physical cap must establish its relation to them.

## Sharp scale

The scale in (5) is attained up to numerical constants. In the \(W_0\) representation take the normalized constant function on \([-b,b]\). Its mass in \(|U_0|\le A\) is

$$
\frac1\pi\int_{-c}^{c}
\left(\frac{\sin v}{v}\right)^2dv,
\qquad c=\frac{Ab}{\epsilon_0}.
\tag{10}
$$

For \(0<c\le1\), this is between \(2c\sin^2(1)/\pi\) and \(2c/\pi\). For \(c>0\), it is at least \(1-2/(\pi c)\). Thus the crossover is \(Ab\asymp\epsilon_0\). Smooth functions supported strictly inside the initial interval approximate the test in \(L^2\); the cap estimate therefore has the same sharp operator-norm order on a dense smooth class. This approximation does not assert a uniform bound on an additional energy or high-moment constraint.

For the axial pair \(k=2\), fixed \(a,b,u_0\), and a fixed retained fraction, (9) gives

$$
r\gtrsim\sqrt{\epsilon_0},\qquad
u\gtrsim\sqrt{\hbar}\,u_0^{5/2}.
\tag{11}
$$

The constants depend on the specified caps and retained fraction. The two off-axis pairs instead give \(r\gtrsim\epsilon_0\) under comparable fixed caps; the axial pair is the earlier restriction as \(\epsilon_0\to0\).

For separate caps on all three pairs, the exact diagonal quadratic model gives the product bound

$$
\|Q_{\mathbf a}(u)\mathcal M_rP_{\mathbf b}\|
\le\prod_{j=1}^3
\min\left\{1,
\left(\frac{2a_jb_jr^{k_j}}{\pi\epsilon_0}\right)^{1/2}\right\},
\qquad (k_1,k_2,k_3)=(2,1,1).
\tag{12}
$$

The single axial restriction remains part of this estimate. Replacing all three factors by one unconstrained phase-volume product would lose that earlier restriction.

## Covariance interpretation

There is a parallel sharp statement for root-mean-square caps. Any state with finite second moments satisfies

$$
\operatorname{Var}(U_0)\operatorname{Var}(W_0)
-\operatorname{Cov}(U_0,W_0)^2
\ge\frac{\epsilon_0^2}{4}.
\tag{13}
$$

If the initial standard deviation of \(W_0\) is at most \(b\), and the final standard deviation of \(U(u)\) is at most \(a\), then (3) and (13) give \(ab\,r^k\ge\epsilon_0/2\). A pure squeezed Gaussian with \(\sigma_{W_0}=b\), \(\sigma_{U_0}=\epsilon_0/(2b)\) and zero covariance attains this threshold. Correlations cannot improve it.

In contrast, a balanced Gaussian has initial standard deviations \(\sqrt{\epsilon_0/2}\). Its final growing width is \(r^{-k}\sqrt{\epsilon_0/2}\), so its axial aperture condition is \(r\gtrsim\epsilon_0^{1/4}\). That is a property of this balanced family. The optimized uncertainty scale under fixed initial conjugate width is \(\epsilon_0^{1/2}\), as in (11). A Gaussian has no compact phase-space support; this covariance assertion and the spectral-cap assertion are separate formulations.

## Endpoint and physical scope

At fixed \(\hbar,u_0>0\), every \(L^2\) input in the exact quadratic model obeys

$$
\lim_{u\downarrow0}\|Q_a(u)\mathcal M_rf\|=0.
\tag{14}
$$

One proof uses (8), takes \(u\to0\) at fixed \(b\), then \(b\to\infty\). Equivalently, the pulled-back projection onto \(|U_0|\le ar^k\) decreases strongly to zero because a canonical coordinate has no \(L^2\) eigenvector at a point. This strong statement is not uniform over all initial states: the unrestricted operator norm of \(Q_a(u)\mathcal M_r\) is one. Initial data chosen separately for each endpoint can carry increasingly large conjugate width.

The actual coupled classical tail and its linearized symplectic flow can be used only after their coordinate comparison is established. More generally, the proof of (5) applies to any two linear observables with scalar commutator \(i\epsilon_0c(u)\), replacing \(\epsilon_0\) in (6) by \(\epsilon_0|c(u)|\). This provides a route to a variable-coefficient metaplectic version when the exact growing covector and an initial conjugate cap are controlled.

None of these statements controls the nonlinear quartic propagation error, a physical radial graph norm, an angular side source, or the minimal-domain endpoint trace. In particular, the optimized aperture scale cannot be substituted for a separately proved full-operator propagation interval. A classical codimension-three escaping manifold does not by itself produce a nonzero quantum port at infinity. Conversely, loss from the specified linear cap can enter the other retained channels; it is not a proof of global spectral absence or of vanishing full exterior feedback.
