# Exploration batch 005

Date: 2026-10-12. Original question: [Physics Atlas #69](../input/69-bfss-higher-rank-excited-states.md). **The assertion remains unresolved.** This batch establishes no positive eigenvalue at a new rank and no rank with bounded positive point spectrum. New mathematical deductions have complete derivations where indicated, but have not been independently reviewed. The supplied papers retain their stipulated authority.

## Full classical comparison

The SU(3) classical problem is now settled for arbitrary coordinates and momenta, including every coordinate rank and without assuming Gauss law. If the spatial angular two-form has ordered skew singular values $\lambda_1\ge\lambda_2\ge\lambda_3\ge\lambda_4\ge0$, then

$$
\boxed{H_{\mathrm{cl}}(X,P)\ge F(\lambda_2,\lambda_3,\lambda_4).}
$$

For $\lambda_3>0$, every finite configuration has strict excess. The Gauss-constrained SU(2)+1 separating sequence approaches equality, so the constrained global infimum is exactly the breakup value. This extends the preceding batch's paired four-color result to the entire classical phase space. See [full-classical-obstruction.md](../work/full-classical-obstruction.md).

The proof diagonalizes the coordinate color covariance, with squared singular values $q_i$. The SU(3) fourth-trace identity and a reverse triangle inequality give the scalar potential bound

$$
V_4\ge B(q):=\frac{(\sum_iq_i)^2}{4}-\frac12\sum_iq_i^2
+\frac14(2q_{\max}-\sum_iq_i)_+^2.
$$

Writing the angular matrix as $L=\sum_i x_i\wedge p_i$ and $y_i=\|x_i\|\|p_i\|$, nuclear-norm rank approximation gives all tail inequalities $\sum_{i>k}y_i^\downarrow\ge\sum_{j>k}\lambda_j$. Thus $y$ is majorized by

$$
\Lambda=(\sum_i y_i-\lambda_2-\lambda_3-\lambda_4,\lambda_2,\lambda_3,\lambda_4,0,\ldots).
$$

Fixing $a_i=y_i/q_i$, the lower energy $\frac12\sum_i a_i z_i+B(z_i/a_i)$ is concave along every coordinate-exchange line. Descent along faces of the permutahedron reaches a permutation of $\Lambda$ with no greater lower energy. At that vertex there are at most four radii, and the established four-radius inequality applies. This reduction is an inequality argument; it assumes no physical equivalence between the original configuration and a paired frame.

Complementary exact results are retained in [kinetic-gauss-reduction.md](../work/kinetic-gauss-reduction.md), [cartan-plane-reduction.md](../work/cartan-plane-reduction.md), and [offblock-gauss-kernel.md](../work/offblock-gauss-kernel.md). They include the exact constrained kinetic inertia, mixed trace identities, and an explicit failure of a stronger proposed kinetic inequality. The off-block family has the quantitative excess ratio $H/F\ge2^{5/3}/3$. These results explain why Gauss law alone did not justify the earlier paired restriction, even though the full energy bound is now proved by another route.

There is no remaining classical leading-coefficient binding candidate to search for at SU(3). The strictness is not uniform near separating configurations and supplies no positive quantum remainder after fermions and operator ordering. Quantum binding from lower-order effects remains open.

## Exact channel upper certificate

The admitted internal SU(2) type $\mu=(7,7,3,0)$ gives a stronger exact upper certificate for the ordinary SU(3) threshold:

$$
\boxed{
\tau_{(8,8,8,0)}\le e_2(7,7,3,0)
\le\frac{57977197}{1505844}
=38.501462966947\ldots.
}
$$

The explicit trial is

$$
\Psi=\left(1-\frac7{15}B+\frac1{30}B^2\right)f_3,
\qquad
f_\omega=c_\omega\det(Z_2Z_2^t)^2e^{-\omega|X|^2/2}s_2,
$$

where $s_2$ has exact fermion weight $(3,3,3,0)$ and $Z_2$ contains two complex coordinate rows. Every term retains the physical highest type $(7,7,3,0)$. See [su2-krylov-trial.md](../work/su2-krylov-trial.md).

The new [fourth Yukawa moment](../work/su2-krylov-moment.md) is pointwise exact. With $Z$ containing all three complex paired rows, $A=ZZ^\dagger$, $P_c=\operatorname{Re}(Z^\dagger Z)$, $R$ the passive three-row color covariance, $t=\operatorname{tr}A$, and $u=\operatorname{tr}R$,

$$
\langle s_2,B^4s_2\rangle
=184t^2-24\operatorname{tr}(A^2)+16tu+48\operatorname{tr}(P_cR).
$$

The complete invariant space has five coefficients; five rational Clifford trace evaluations determine them exactly. Finite factorial Gaussian sums then give

$$
\langle B^2\rangle=136/\omega,\qquad
\langle B^4\rangle=54768/\omega^2,\qquad
\langle VB^4\rangle=8711320/\omega^4.
$$

The polynomial multiplying $B^2f_\omega$ is not harmonic. Orthogonal Fischer decomposition and its overlap with the original harmonic seed prove the kinetic upper estimate

$$
T_{22}\le\omega\left[\frac{47}{4}\langle B^4\rangle
-2\langle B^2\rangle^2\right]=606532/\omega.
$$

The further holomorphic identity $\Delta(PB^2s_2)=(288+32\deg P)Ps_2=544Ps_2$ shows that this upper estimate is saturated. The entire three-state compression is therefore exact. The displayed trial has norm squared $13943/675$ and form value exactly $57977197/72900$, proving the rational certificate. Its [calculation](../work/su2_krylov_trial.py), [result](../work/su2-krylov-result.json), [Clifford certificate](../work/su2_krylov_moment.py), and [Gaussian factorial calculation](../work/krylov_gaussian_moment.py) are retained. No statistical integration enters this bound.

This improves the earlier $41.6855$ upper certificate. It concerns the ordinary sector without prescribing color-conjugation sign. An upper bound on a threshold cannot be used as a lower comparator to prove binding.

## Dressed internal trial

The exact matrix-exponential functional now includes a homogeneous harmonic polynomial $P$ and an optional invariant amplitude. Its reduced kinetic form contains the additional term

$$
\left\langle\operatorname{Im}\frac{\nabla P}{P}\cdot
\operatorname{Im}\alpha\right\rangle,
$$

where $\alpha$ is the fermionic connection of $e^{-sB}s_N$. Dropping this polynomial phase term would give an incorrect kinetic energy. A division-free numerator controls polynomial zeros. See [polynomial-dressed-trial.md](../work/polynomial-dressed-trial.md).

For $P_n=\det(ZZ^t)^n$ with $m$ complex rows and $d$ colors, complex polar decomposition gives an exact sampler for $|P_n|^2e^{-\beta|Y|^2}$. Its positive polar matrix is complex Wishart with $d+2n$ columns; its independent Haar Stiefel frame is accepted with probability $|\det(UU^t)|^{2n}$. At the internal SU(2) parameters $(m,d,n)=(2,3,2)$, the exact acceptance probability is $1/3$. This avoids putting the polynomial itself in an importance weight.

Two independent 4096-sample runs evaluate the resulting exact type $(7,7,3,0)$ using one-particle matrices of size $48$ and vacuum frames of size $24$. The second run fixes $s=0.2$ and gives

$$
E_{\mathrm{MC}}=33.86752683,
\qquad\mathrm{bootstrap\ SD}=0.09690655,
\qquad\mathrm{ESS}=2150.36.
$$

Its polynomial phase contribution to the dimensionless kinetic energy is $1.37339802$. The pilot estimate at the same dressing is $33.4503\pm0.1653$; their difference is retained as a sampling limitation. Pilot points at larger dressing have very low effective sample size and are not reliable energy estimates. Full metadata, samples, diagnostics, commands, and uncertainty limits are in [su2-dressing-search.md](../work/su2-dressing-search.md). Neither run is certified quadrature.

The admitted channel appears substantially cheaper than the existing SU(3) trial near $42.36$. Together with the independent rational upper certificate, this makes further precision at that SU(3) point a poor next step. A qualitatively different trial or a stronger exact symmetry restriction is needed.

## Exact superspin trial

There is now a nonzero local trial in a specified positive-threshold superspin sector. Choose the eight positive-$h$ complex charge components for $h=e_1+e_2+e_3$, with Hermitian orthonormal, bilinearly isotropic spinors $v_i$, and define

$$
\mathcal T=\frac1{16}\prod_{i=1}^8D(v_i).
$$

For every $\omega>0$,

$$
\boxed{
0\ne\mathcal T\bigl(e^{-\omega|X|^2/2}s_3\bigr)
\in\mathcal H^+_{3,(9,9,9,0)}.
}
$$

It is also an ordinary highest vector of type $(10,10,10,0)$. On the active Clifford factor the normalized charge product is the rank-one map from the lowest to the highest line of the $84$. This selects the stated superspin exactly. Nonvanishing follows from the degree-sixteen term: at three noncommuting embedded SU(2) coordinates, its eight creation vectors have Gram determinant $9$ after normalizing the bracket directions. The [local proof, normalization, domain argument, and finite recurrence](../work/superspin-eight-charge-trial.md), together with the [rank certificate](../work/eight-charge-rank-certificate.py), are saved.

For any appropriate ordinary highest trial of type $(8,8,8,0)$, with $P$ the superspin $(9,9,9,0)$ projector,

$$
\|\mathcal T\psi\|^2=\frac{399}{1196}\langle\psi,H^8P\psi\rangle,
\qquad
q[\mathcal T\psi]=\frac{399}{1196}\langle\psi,H^9P\psi\rangle.
$$

The local construction therefore weights the selected spectral distribution upward by $H^8$. A poor quotient for it would not exclude a better quotient for the bounded projection $P\psi$. Its finite Gaussian/Wick energy functional has been specified but not evaluated. The available computable threshold lower bound $L(9)=1.3127\ldots$ is also not claimed sufficient for this trial.

The [finite superspin catalogue](../work/superspin-8880-projector.md) identifies 31 possible types from the ordinary seed, with one quadratic-Casimir collision resolved by the quartic Casimir. It supplies exact central filters and reproducible finite certificates. A more economical local identity is

$$
A=H(C_J+18)-\frac i2\sum_aJ_aD^tS_aD=HC_W.
$$

If an affine function $a+bc_2(\kappa)$ is a valid threshold lower envelope on the finite support, then

$$
\|H\psi\|^2<a\,q[\psi]+b\langle\psi,A\psi\rangle
$$

is sufficient for a positive subthreshold eigenvalue in some supported superspin. No favorable instance of this inequality has been established. See [local-superspin-moment.md](../work/local-superspin-moment.md). High-order filters require smooth amplitudes; the earlier unsmoothed $V_4/|X|^2$ shape factor needs replacement or additional domain control before eight charges are applied.

## Low-label lower-bound issue

The principal-axis analysis now retains fast fermion occupation. For $s>0$ and transverse radius $\rho$,

$$
\boxed{sN_f+B_\perp\ge4s-4\sqrt{s^2+8\rho^2}.}
$$

This is sharp at fixed $\rho$, and improves the isolated fermion norm estimate. On the minimal allowed stabilizer block $\nu=(6,0,0,0)$, the unperturbed oscillator energy is $4\sqrt2R$, and

$$
PB_\perp^2P=48\sqrt2\,P/R.
$$

Its image lies entirely at energy $6\sqrt2R$, giving the exact unperturbed Schur coefficient $24/R^2$. It is not a bound for the interacting complementary resolvent. See [su2-transverse-occupation.md](../work/su2-transverse-occupation.md).

The [principal-axis geometry](../work/su2-principal-axis-geometry.md) gives the exact density $j=R^2\det(I-G/R^2)$, the positive angular/gauge kinetic squares, the half-density correction, and the invariant IMS cost. Radial Hardy energy compensates the combined geometric loss on cones $\operatorname{tr}G/R^2\le0.47072\ldots$. The partition still costs $\pi^2/[8(\Delta\beta)^2|X|^2]$.

An exact [frozen charge calculation](../work/frozen-charge-square.md) prevents a false shortcut: the averaged frozen square equals $H_R-9B_\perp/16$, and a low-type frozen trial has energy $-9/R^2+O(R^{-5})$. The full principal-axis Hamiltonian retains the missing kinetic, gauge, density, and localization terms. No global useful numerical lower bound at $\mu_2\ge6$ has been obtained.

## Actual eigenfunction localization

At every fixed rank there is $a_N>0$ such that every actual physical BFSS eigenfunction satisfies

$$
\boxed{e^{a_NV_4/\sqrt{1+|X|^2}}\psi\in L^2.}
$$

The proof uses the eigenfunction IMS identity with multiplier $(1+|X|^2)^{-1/4}\exp(\min(a_NV_4/\sqrt{1+|X|^2},L))$. The polynomial gradient bound $|\nabla(V_4/\sqrt{1+|X|^2})|^2\le C_NV_4$ absorbs its derivative, and the linear negative Yukawa part becomes bounded after the inverse-radius weight. It assumes no prior separate energy moments. See [transverse-eigenfunction-localization.md](../work/transverse-eigenfunction-localization.md).

This gives cubic-exponential decay on noncommuting cones and the Gaussian fast scale near regular valleys. It supplies no increasing weight along the slow commuting direction, so it does not imply the first radial moment or absence of embedded eigenstates.

The [moment analysis](../work/eigenfunction-moment.md) proves the bosonic form inequality $T+V_4\ge\sqrt{2N}|X|$. On the physical charge domain, a finite first spatial moment is equivalent to finite kinetic, quartic, and absolute Yukawa expectations. A genuine exterior sector gap implies radial exponential decay without first assuming those moments. Arbitrary embedded and threshold eigenfunctions remain outside that argument.

An [unconditional inverse-radius weighted virial identity](../work/weighted-moment-regularity.md) is also available. It does not justify removing the weight. An explicit full 256-state frozen supersymmetry multiplet retains the negative fast Yukawa term in every state, so multiplet tracing cannot supply the missing moment theorem.

## Continuation

The full classical SU(3) leading coefficient is exhausted. The old ordinary quantum trial is less competitive after the improved internal certificate. The exact nonzero superspin construction is a concrete next variational target, with finite energy evaluation and a useful threshold lower comparison still missing. The eigenfunction estimate narrows the absence problem to slow valley decay and exact channel matching.

All numerical runs and finite certificates recorded in this batch have finished. Source/data links and scoped whitespace are checked before publication; no additional whole-proof audit was commissioned, consistent with [ENTRY.md](../ENTRY.md). Neither a subthreshold trial nor an absence theorem has been established, much less the required unbounded exact positive point spectrum at every fixed $N\ge3$. The task remains active; [STATUS.md](../STATUS.md) records the current state.
