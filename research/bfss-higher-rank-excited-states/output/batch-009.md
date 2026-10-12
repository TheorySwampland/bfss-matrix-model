# Ninth research batch

Date: 2026-10-12. The original assertion remains unresolved: this unit has neither constructed an unbounded positive point spectrum at every fixed rank nor bounded it at a counterexample rank. This batch excludes all subthreshold spectrum and a threshold eigenstate in every sufficiently large ordinary Spin(9) rectangle of the full SU(3) operator. It also develops exact angular estimates and identifies precise obstructions to two proposed general absence mechanisms. The new deductions have not been independently reviewed.

## Ordinary rectangular exclusion

For $\lambda_k=(k,k,k,k)$ and all sufficiently large integers $k$, let $\tau_k^J$ be its actual $2+1$ essential threshold. The [global comparison](../work/rectangular-global-gluing.md) proves

$$
\boxed{
\inf\sigma(H_3|_{\lambda_k})=\tau_k^J,
\qquad
\sigma(H_3|_{\lambda_k})\cap(-\infty,\tau_k^J)=\varnothing,
\qquad
\ker(H_3|_{\lambda_k}-\tau_k^J)=\{0\}.
}
\tag{A}
$$

Thus the subleading binding gap in this ordinary rectangular family is exactly zero for sufficiently large $k$. The proof covers the actual interacting operator. Its ingredients are the enlarged quantum core, a threshold-relative complementary gap, retained-channel cancellation, a charge-map Schur identity, and invariant IMS gluing. A single charge need not preserve an ordinary rotation sector; the Schur construction restricts only its input and retains the full output space, so the inverse is needed only in the original sector.

The theorem does not exclude point eigenvalues above $\tau_k^J$. It does not assert the corresponding statement at every prescribed exact superspin/conjugation threshold, and it does not control all angular types. Consequently it does not resolve the original unbounded-positive-point-spectrum assertion.

## Exact angular core

The [angular matching theorem](../work/angular-matching-core.md) replaces the coherent-state angular error by an exact finite-dimensional inequality. For an orbital Spin(9) type $\nu$, put

$$
\begin{aligned}
\mathcal C_9(\nu)&=\sum_{i=1}^4\nu_i(\nu_i+9-2i),\\
K_\nu&=\nu_1^2+7\nu_1-\nu_2-\nu_3-\nu_4,\\
\gamma_\nu&=[\mathcal C_9(\nu)-3K_\nu]_+.
\end{aligned}
$$

For the actual SU(3) bosonic form, without a Gauss constraint,

$$
\boxed{
T+V_4\ge C_*\gamma_\nu^{2/3}
+\frac{\gamma_\nu}{11|X|^2},
\qquad C_*=9\,2^{-4/3}.
}
\tag{1}
$$

The proof uses the complete graph on nine spatial coordinates. For a unit vector in $V_\nu$, the edge numbers $\langle J_{ij}^2\rangle/K_\nu$ satisfy the vertex-degree and odd-subset inequalities of Edmonds' matching polytope. Spin(8) branching supplies the degree bound; the Casimir of each odd coordinate subgroup supplies its odd-subset bound. Their total is $\mathcal C_9(\nu)/K_\nu$, so the representing convex combination assigns at least $\mathcal C_9(\nu)/K_\nu-3$ mass to four-edge matchings. Consequently

$$
\sum_{i<j}w_{ij}J_{ij}^2
\ge\gamma_\nu\min_{|M|=4}\sum_{\{i,j\}\in M}w_{ij}
\qquad(w_{ij}\ge0).
\tag{2}
$$

On each full-rank Gram fiber of $X\in\mathbb R^{9\times8}$, the actual spatial orbit directions are mutually orthogonal, with squared lengths $q_i+q_j$ and $q_9=0$. Bessel's inequality and Haar disintegration therefore allow $w_{ij}=(q_i+q_j)^{-1}$ in (2). The resulting minimizing matching has real momenta at the same coordinate $X$, with four angular singular values $\sqrt{\gamma_\nu}$. Applying the previously proved classical radius inequality at that same coordinate gives (1). No singular frame is differentiated, and no coherent-state smoothing is used.

For the exact orbital rectangle, $\gamma_\nu=k(k+4)$. Fixed fermionic and superspin-to-ordinary shifts give the uniform coefficient $\gamma_k=k^2-O(k)$ on the relevant ordinary reducing sum. The pointwise Yukawa bound then yields, for vectors supported in $|X|\le L$,

$$
q_3\ge C_*k^{4/3}-C_0k^{1/3}
+\frac{\gamma_k}{11L^2}-B_3L.
\tag{3}
$$

At $L=c_0k^{2/3}$ with sufficiently small fixed $c_0$, the excess above every energy $E_k\le C_*k^{4/3}+C_Ek^{1/3}$ is at least $d_0k^{2/3}$. Nested radial localization gains $k^{-2}$ in squared norm at each step. Thus exact eigenfunctions in this energy range satisfy

$$
\boxed{
\|\mathbf1_{\{|X|\le c_*k^{2/3}\}}\psi_k\|
=O(k^{-\infty}).
}
\tag{4}
$$

This includes rectangular ordinary subthreshold sequences and both conjugation signs of rectangular exact superspin. It strengthens the previous $k^{8/15}$ core. It does not exclude an eigenfunction supported farther out.

## Sharp internal remainder

The [SU(2) angular estimate](../work/su2-angular-remainder.md) works on the ungauged internal Hilbert space, uniformly in every color representation. If $\mu$ is the ordinary internal Spin(9) label, $G=B^tB$, and $m=(\mu_3-6)_+$, it gives

$$
T\ge\frac{m(m+5)}2\operatorname{tr}(G^{-1}).
\tag{5}
$$

The polar fiber is $\mathrm{SO}(9)/\mathrm{SO}(6)$. For each of the three nonzero Gram directions, the appropriate orbit derivatives have inverse inertia $q_i^{-1}$. Their square is an SO(7) Casimir on the SO(6)-invariant multiplicity space, bounded below by the third orbital label times that label plus five. The finite fermion shift gives (5). The [column-conditioning derivation](../work/internal-color-transfer.md) supplies a complementary expression of the same mechanism.

The scalar energy in (5) plus the quartic potential is at least both $C_*[m(m+5)]^{2/3}$ and $\sqrt{6m(m+5)}\,|B|$. Absorbing the exact Yukawa norm into the latter bound produces

$$
\boxed{
H_2^{\rm ung}\big|_\mu
\ge C_*\left[\mu_3^{4/3}-\frac{40}{3}\mu_3^{1/3}\right].
}
\tag{6}
$$

Ungauged positivity covers the small-label range where this displayed lower bound is negative. The estimate is independent of the first two rows and the color charge. Combined with the determinant-Gaussian upper bounds, it upgrades the actual ordinary and both-sign superspin rectangular thresholds to

$$
\tau_k=C_*k^{4/3}+O(k^{1/3}).
\tag{7}
$$

This is a two-sided rectangular remainder. A uniform anisotropic remainder with the full function $F(\mu_1,\mu_2,\mu_3)$ is not established.

## Occupied internal channel

The [exact fast-fiber calculation](../work/occupied-fast-fiber.md) counts the full supersymmetric number $N=N_b+N_f$. Residual U(1) neutrality makes $N$ even. Each creator carries an internal color doublet, so level $N$ has color spin at most $N/2$. The first occupied level has stabilizer module $F_{16}|_{\mathrm{Spin}(8)}\otimes(1\oplus3)$.

The [actual ordinary label transfer](../work/occupied-channel-label.md) gives $\mu_3\ge(k-N-4)_+$ for a rectangular superspin constituent, without assuming that occupation projection commutes with nonlocal superspin. Applying (6) and the exact threshold upper bound proves

$$
\boxed{
e_{k,N}^{\rm enl}\ge\tau_{k,\chi}-18C_*k^{1/3}N
\qquad(N\ge2),
}
\tag{8}
$$

uniformly in all internal colors, both signs, and all occupations, including $N\gtrsim k$. The [full proof](../work/threshold-relative-occupation.md) also treats the ordinary rectangle with the same coefficient.

For that ordinary rectangle, the occupation-zero coefficient retains the exact physical ordinary channel threshold. This follows from genuine ordinary covariance and the scalar color-singlet fast vacuum. Hence the full scalar-background principal form obeys

$$
q_0[u]\ge\tau_k^J\|u\|^2+q_{\rm center}[u]
+\left[(1-\epsilon)\omega_0R-18C_*k^{1/3}\right]\langle N\rangle_u
-C\epsilon^{-1}R^{-2}\|u\|^2.
\tag{9}
$$

Its occupied restriction has a gap $\tau_k^J+cR$ for $R\ge Kk^{1/3}$. The corresponding occupied estimate is also valid for ordinary constituents of exact superspin. The exact superspin vacuum identification remains a distinct normalized-charge transfer problem; (9) does not assume that the raw occupation-zero projection already preserves it.

The [color-domination obstruction](../work/color-domination-obstruction.md) records why a scalar diamagnetic shortcut cannot replace the actual angular and color argument.

## Retained form and Schur cancellation

The [covariant diagonal calculation](../work/covariant-channel-diagonal-form.md) proves a stronger retained-channel estimate. Its entire leading diagonal coefficient vanishes when the internal SU(2) tuple commutes. This includes the density contribution caused by the moving spectral axis, as well as the fixed-slice and Berry terms. The rank-one-minors estimate then replaces the former $|B|R^{-2}$ term by $R^{-3}\|[B,B]\|$.

For the exact covariant embedding $J$, on the physical internal sum $\Pi_9$,

$$
q_3[Jf]\ge(1-CR^{-3})q_s[f]-CR^{-2}\|f\|^2,
\tag{10}
$$

and its off-diagonal charge block satisfies $\|(1-JJ^*)Q_\alpha Jf\|^2\le CR^{-3}q_s[f]+CR^{-2}\|f\|^2$. A normalized smooth fast cutoff gives an actual supported form-domain embedding. All constants are uniform over higher angular labels. The [internal spectral-window graph estimate](../work/internal-window-graph-bound.md) is retained as a separate auxiliary result; its size estimate alone would not prove the cancellation in (10).

The [closed-charge Schur identity](../work/supersymmetric-schur-identity.md) keeps the positive off-diagonal square before minimizing. If a consistent projection splits a closed symmetric charge into blocks $A,B,C$, and the actual complementary form operator is $L_0$, then

$$
\mathfrak f_E[x]
=\|Ax\|^2-E\|x\|^2+\|Bx\|^2
-\|T_EAx+U_EBx\|^2,
\tag{11}
$$

where $T_E=(B^*(L_0-E)^{-1/2})^*$ and $U_E=(C(L_0-E)^{-1/2})^*$. This formula also applies to minimal Dirichlet charges; self-adjointness of the compressed charge is unnecessary.

Under an actual threshold-relative complementary gap $L_0-E\ge cR$ and the stated raw defect estimates, $\|T_E\|\le CR^{-3/2}\sqrt{1+E/R}$. Combining (11) with the retained bounds loses only one factor $1+E/R$. At $E=\tau_k$, the nonangular error has scale

$$
R^{-2}+\frac{\tau_k}{R^3}+\frac{\tau_k^2}{R^4}.
\tag{12}
$$

These errors are smaller than the channel angular barrier $k^2/R^2$ when $R\gg k^{1/3}$. The [actual complementary-gap proof](../work/actual-threshold-complement-gap.md), supported by the [exact kinetic comparison](../work/intrinsic-tube-kinetic-comparison.md), now supplies the needed full-operator gap on the compatible Dirichlet domain:

$$
QH_{\lambda_k}Q\ge\tau_k^J+cR,
\qquad R\ge Kk^{1/3},
\qquad R^5\ge K(\tau_k^J+R)^2.
\tag{12a}
$$

The proof uses a physical fast cutoff at $L=M\sqrt{\tau_k^J+R}/R$ with fixed large $M$. Its outside potential exceeds the threshold, while its IMS loss is at most $CR/M^2$. Inside, the exact ambient kinetic square retains the internal kinetic coefficient and loses only a small controlled fast coefficient. The quartic mixed term is absorbed with $\epsilon=aR/(\tau_k^J+R)$. Scalar occupation and the explicit scalar Gaussian control the leakage from covariant orthogonality. No logarithm, covariant Gaussian-tail assumption, or replacement of the interacting complement by a frozen inverse is required.

Choose $R_k=k^{3/5}$. It lies inside the $k^{2/3}$ quantum core and satisfies (12a) throughout the larger-radius region. Exact Schur completion recovers an annular full-norm excess $c\min\{R,k^2/R^2\}$. The established singleton and noncommuting estimates cover the other shape regions. Their invariant partition errors have size $C/R^2$ and are absorbed uniformly. This proves (A), including the absence of a threshold eigenvector.

## Absence-route obstruction

The [complex-dilation calculation](../work/complex-dilation-obstruction.md) classifies the sharp positivity cone of constant homogeneous combinations of the actual physical BFSS forms:

$$
aT+bV_4+cV_F\ge0
\quad\Longleftrightarrow\quad
a,b\ge0,\qquad c^2\le ab.
\tag{13}
$$

Separated singleton vacuum packets, their real dilations, and coordinate inversion saturate its boundary. Consequently the uniformly complex-dilated expression $e^{-2i\theta}T+e^{4i\theta}V_4+e^{i\theta}V_F$ has numerical-range closure $\mathbb C$ whenever $\sin3\theta\ne0$. This is not a spectral-set statement. It also fails to be a bounded form perturbation on the original physical form domain.

Balanced dilation of slow centers and fast normals preserves the principal supersymmetric cancellation. The exact charge, however, has an additional mixed derivative with phase $e^{-5i\theta/2}$. The [collision calculation](../work/balanced-dilation-collision.md) proves that fixed slow/fast dilation weights cannot extend as a $C^1$ vector field through all higher-rank exterior collision strata. A viable deformation would have to adapt to the cluster structure and control those mixed terms.

Finally, the [analytic coupled comparison model](../work/analytic-coupled-counterexample.md) has a nonnegative analytic matrix potential,

$$
V(x)=\frac{b(x)b(x)^t}{x^4+1},
\qquad b(x)=\binom{x^2+1}{x(x^2-1)},
$$

essential spectrum $[0,\infty)$, and the exact embedded eigenfunction $e^{-x^2/2}(1,x)^t$ at energy $2$. Its potential matrices generate the full matrix algebra, and it admits an analytic local supersymmetric factorization, extendable to sixteen local charges. Thus analyticity, rapid decay, channel connectivity, and the abstract supersymmetry algebra alone do not establish radiation injectivity. The model is not BFSS and has none of the required BFSS-specific gauge, rotation, or polynomial-potential identities.

## Remaining objective

The exact angular core, occupied-channel estimate, and full exterior comparison now exclude ordinary rectangular subthreshold states for sufficiently large $k$. The geometric remainder, complementary inverse, and projection domains have all entered the proof. The remaining spectral question concerns other angular families, prescribed exact superspin thresholds, and embedded energies. At ranks $N\ge5$, the previously proved zero essential threshold in every exact known sector still requires an embedded-eigenvalue mechanism or an applicable absence theorem.

No new numerical trial run or independent review was commissioned in this batch. The objective retains every fixed-rank and exact-eigenvalue quantifier of the original question.
