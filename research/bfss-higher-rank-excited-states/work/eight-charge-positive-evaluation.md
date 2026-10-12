# Positive eight-charge evaluation

**Batch 008 update (2026-10-12).** Deterministic amplitudes for every eight-charge and ninth-charge exterior grade are now implemented. The [complete calculation](eight-charge-full-energy.md) gives $E(3)=94.7047\pm5.1227$ (statistical standard error); neither this result nor the [partial width scan](eight-charge-width-curve.md) supplies a binding candidate. The Gaussian family remains unresolved. The status and body below preserve the historical batch-007 record, including its then-open amplitude implementation.

Date: 2026-10-12. Status: exact reductions for the full finite-coupling trial; its norm and energy have not yet been evaluated. This is the entry for the work following the earlier [ordered-Wick pilot](eight-charge-evaluation.md).

## Result

The full eight-charge Gaussian trial admits positive estimators of both its norm and its energy numerator, with a dimension-independent bound on the additional fermion sampling variance. Its radial integral also has an exact positive quadrature. The remaining obstacle is a deterministic scalar amplitude for the lower exterior grades; stochastic amplitude estimates cannot simply be squared.

The [Slater reconstruction](eight-charge-slater-batch007.md) proves the complete reconstruction and variance statement. The [polynomial bound](eight-charge-polynomial-bound.md) restricts every possible width beating the known channel certificate to

$$
\frac14<\omega<10.
$$

Neither result establishes a bound state or excludes this Gaussian family throughout that interval.

## Positive reconstruction

Write the scaled state as

$$
\Psi_g(X)=e^{-|X|^2/2}F_g(X),\qquad
F_g=\sum_{k=0,2,4,6,8}F_{g,k},\qquad
g=\omega^{-3/2}.
$$

For a Haar-distributed orthonormal $k$-frame $Q$ in $\mathbb C^{64}$, set

$$
\mathcal A_k(X,Q)=\langle Q_1\wedge\cdots\wedge Q_k,F_{g,k}(X)\rangle.
$$

Then $\binom{64}{k}|\mathcal A_k|^2$ is an unbiased nonnegative estimator of $\|F_{g,k}\|^2$. The relative variance of the sum over grades, conditional on $X$, is at most $448/65$. This controls the fermion sampling contribution; it does not bound angular variation of the bosonic integrand.

Choose any one of the eight isotropic charges $D$ entering the trial. The physical anticommutation identities give $D\Psi_g=0$ and

$$
\langle\Psi_g,H_g\Psi_g\rangle
=\frac12\|D^*\Psi_g\|^2.
$$

The ninth-charge state has odd grades at most nine. Its analogous conditional Slater relative variance is at most $99/13$. The physical Rayleigh quotient is $\omega$ times the ratio of these scaled integrals.

## Radial integration

The stripped polynomials $F_g$ and $e^{|X|^2/2}D^*\Psi_g$ have degrees at most sixteen and eighteen. Average the squared scalar amplitudes at $X=\rho u$ and $X=-\rho u$. The resulting functions are polynomials in $t=\rho^2$ of degree at most sixteen and eighteen, respectively. The radial Gaussian measure has density $t^{35}e^{-t}/\Gamma(36)$.

A common ten-node generalized Gauss–Laguerre rule with parameter $35$ therefore evaluates both radial integrals exactly. Its weights are positive. Sampling only $u\in S^{71}$ and the Slater frame leaves twenty deterministic scalar-amplitude evaluations for each direction and frame. Using the same frame at all radial nodes retains the preceding fermion variance bounds: radial integration replaces a rank-one matrix $|F_{g,k}\rangle\langle F_{g,k}|$ by a positive matrix, to which the same second-orbit-moment inequality applies.

## Scalar amplitude

The scalar-amplitude requirement is materially smaller than the original full Fock-vector norm. A deterministic expansion into $R$ Clifford words needs $R$ Wick Pfaffians per Slater amplitude, rather than $R^2$ pairwise overlaps. The Pfaffians have order at most sixteen for the norm and eighteen for the positive energy numerator.

The [normal-order formula](eight-charge-normal-order.md) gives the complete finite-$g$ grade-eight determinant and grade-six scalar-amplitude formula. Several exact restrictions reduce that expansion:

* Final exterior grade $k$ selects exactly $(8-k)/2$ annihilator pieces among the eight charges.
* The positive-charge creator entries commute. Their differential parts involve only barred holomorphic coordinates, whereas their multiplication coefficients are holomorphic in the unbarred coordinates and the three transverse rows. Consequently the entire finite-$g$ grade-eight amplitude is one determinant.
* Every annihilator coefficient contains at most one barred coordinate. Grade six therefore involves one annihilator and only its first barred-coordinate correction, together with its derivative acting on the later creator coefficients. This gives a determinant formula without a dense derivative jet.
* For a fixed derivative diagram, eliminate its kinetic vertices. Every remaining internal color edge comes from an internal fermion contraction. There are at most $(8-k)/2\le4$ such edges, so direct color-index summation has at most $8^4=4096$ terms per fixed spatial, spinor, and Slater-column assignment. For the ninth-charge odd grade $k$, the count is $(9-k)/2\le4$, giving the same bound. This is not a bound on the total number of those assignments.

Derivative terms still matter. The [Gaussian closure calculation](eight-charge-gaussian-closure.md) proves that the first middle charge preserves a pure Gaussian, while the second generally produces a coherent sum of at most four Gaussians and violates the single-Gaussian Plücker relation. The connected three-charge derivative tensor also survives; it has the reduced Fierz form recorded in the [cubic obstruction](eight-charge-cubic-obstruction.md). A complete implementation still needs the remaining lower-grade amplitudes and the ninth-charge amplitudes. No full finite-scale numerical quotient was produced in this batch.

## Exact comparison

Once the missing integrated coefficients are known, write $z=g^2=\omega^{-3}$ and

$$
N_0(g)=g^2A(z),\qquad
N_T(g)+gN_B(g)+g^2N_V(g)=g^2C(z),
$$

where $\deg A\le7$, $\deg C\le8$, $A(z)>0$, and $C(z)\ge0$ for $z>0$. For any positive rational comparator $U$, exclusion of the full family is equivalent to

$$
C(z)^3-U^3zA(z)^3\ge0\qquad(z>0).
$$

This is a univariate polynomial problem of degree at most twenty-four. The existing rational channel upper certificate is $U=51534881/1043076$. The polynomial bound justifies restricting a prospective subthreshold search to $1/4<\omega<10$; it does not supply the missing coefficients or their sign certificate.
