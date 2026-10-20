# Point spectrum confinement penalty

Date: 2026-10-20. Batch: 054. Status: a direct variational characterization of physical point spectrum from the existing eigenstate first moment, with a finite-radius necessary inequality and an energy-grid exclusion criterion. No BFSS variational value or certified numerical lower bound is evaluated here. The original assertion remains unresolved. The deductions await independent review.

The root [ENTRY](../ENTRY.md) was read in full. The inputs are the specified physical Hamiltonian, the unrestricted [SU(3) first moment](su3-coupled-escape.md), the [SU(4) first moment](su4-global-current-first-moment.md), and, only for the explicitly identified high-superspin source class, the [polynomial point budget](high-superspin-point-band-budget.md). This route tests an actual eigenvector through its residual and physical position moment. It does not require an outgoing radiation coefficient, pole spacing, or a limiting absorption constant.

## Physical form

Fix a rank and use the original physical energy normalization. Write

$$
H=h_N,\qquad \rho=(1+|X|^2)^{1/2},\qquad
m(u)=\|\rho^{1/2}u\|^2.
\tag{1}
$$

The Hilbert space is the full gauge-singlet space, with both parities and all ordinary angular types. For real \(e\) and \(\delta>0\), define the closed positive form

$$
\begin{aligned}
\mathfrak a_{\delta,e}[u]
&=\|(H-e)u\|^2+\delta m(u),\\
\mathcal V
&=D(H)\cap D(\rho^{1/2}).
\end{aligned}
\tag{2}
$$

The form is densely defined because it contains the physical compact smooth core. It is closed: a sequence Cauchy for its form norm is Cauchy for both closed graph norms in (2), and their Hilbert limits coincide. Let \(A_{\delta,e}\) be the associated self-adjoint operator. The notation \(A_{\delta,e}=(H-e)^2+\delta\rho\) means this form sum; it makes no assertion about an operator-sum domain.

For every fixed \(\delta>0\), \(A_{\delta,e}\) has compact resolvent. Indeed, a form-bounded sequence has bounded \(H\) graph norm and bounded \(m\). The latter gives

$$
\|\mathbf1_{\rho>R}u\|^2\le R^{-1}m(u).
\tag{3}
$$

On a fixed physical ball, the polynomial matrix potential is bounded and the principal part of \(H\) is \(-\Delta/2\). Interior elliptic regularity bounds the local \(H^2\) norm by \(\|Hu\|+\|u\|\). Local Rellich compactness and (3) give global precompactness. The finite Clifford dimension at a fixed rank and the closed gauge-singlet condition preserve this argument.

Denote the eigenvalues of this auxiliary compact-resolvent operator, with multiplicity, by

$$
0<\lambda_1(\delta,e)\le\lambda_2(\delta,e)\le\cdots .
\tag{4}
$$

These are diagnostic eigenvalues. They are not asserted to be eigenvalues of \(H\).

## Exact small-penalty limit

Suppose \(e>0\), the physical eigenspace \(\mathcal E_e=\ker(H-e)\) has finite dimension \(d_e\), and every vector in it has finite first moment. Both hypotheses are available at ranks three and four from the cited results. On this finite-dimensional space let \(M_e\) be the positive matrix of the form \(m\), with eigenvalues

$$
1\le\mu_1(e)\le\cdots\le\mu_{d_e}(e).
\tag{5}
$$

If the eigenspace is zero, the list is empty. Then, for every fixed \(k\),

$$
\boxed{
\lim_{\delta\downarrow0}\frac{\lambda_k(\delta,e)}{\delta}
=
\begin{cases}
\mu_k(e),&k\le d_e,\\
+\infty,&k>d_e.
\end{cases}}
\tag{6}
$$

To prove the upper bound, use the first \(k\) moment eigenvectors of \(\mathcal E_e\) in the min-max principle. Their residual is exactly zero, so \(\lambda_k(\delta,e)\le\delta\mu_k(e)\).

For the converse, suppose along \(\delta_j\downarrow0\) that \(\lambda_k(\delta_j,e)/\delta_j\le C\). Choose orthonormal bases of the first \(k\) spectral subspaces of \(A_{\delta_j,e}\). Every unit vector in each subspace satisfies

$$
\|(H-e)u\|^2\le C\delta_j,\qquad m(u)\le C.
\tag{7}
$$

The compactness argument above, now uniform because both bounds in (7) are uniform, gives simultaneous strong convergence of the \(k\) basis vectors after taking a subsequence. Their limits are orthonormal and, by closedness of \(H\), belong to \(\mathcal E_e\). In particular \(k\le d_e\). For every fixed coefficient vector, lower semicontinuity of \(m\) bounds its limiting moment by the liminf of the corresponding penalty quotient. Finite-dimensional min-max then gives \(\mu_k(e)\le\liminf\lambda_k(\delta_j,e)/\delta_j\).

Finally the quotients are monotone as the penalty decreases: the forms

$$
\delta^{-1}\|(H-e)u\|^2+m(u)
\tag{8}
$$

increase when \(\delta\downarrow0\). Their min-max values therefore have limits. This completes the proof, including divergence when \(k>d_e\).

Consequently a bounded sequence of first quotients is an exact point-spectrum criterion:

$$
e\in\sigma_{\mathrm p}(H)
\quad\Longleftrightarrow\quad
\lim_{\delta\downarrow0}\frac{\lambda_1(\delta,e)}{\delta}<\infty,
\tag{9}
$$

at the ranks and energies with the stated moment theorem. The same limit counts the entire multiplicity through (6). A continuum Weyl sequence with mass escaping in position cannot produce a bounded quotient. The argument does not assume that a positive eigenvalue is isolated from the continuous spectrum.

## Compact energy window

Let \(I=[a,b]\Subset(0,\infty)\), and put

$$
\Lambda_I(\delta)=\min_{e\in I}\lambda_1(\delta,e).
\tag{10}
$$

The minimum exists. In fact the triangle inequality in the direct-sum space of the two terms of (2), followed by min-max, gives for every \(k\)

$$
\left|\sqrt{\lambda_k(\delta,e)}
-\sqrt{\lambda_k(\delta,e')}\right|\le|e-e'|.
\tag{11}
$$

The compactness proof of (6), now also extracting \(e_j\to e\in I\), proves

$$
\boxed{
\lim_{\delta\downarrow0}\frac{\Lambda_I(\delta)}{\delta}
=
\min_{\substack{e\in I\cap\sigma_{\mathrm p}(H)\\
u\in\mathcal E_e,\ \|u\|=1}}m(u).
}
\tag{12}
$$

The right side is \(+\infty\) if no such eigenvector exists. If nonempty, the finite total point multiplicity on \(I\) makes the right side an attained minimum. The same conclusion follows directly by compactness for a minimizing eigenvector sequence with bounded moment.

Write the available eigenstate moment bound in the unambiguous squared convention

$$
Hu=eu,\quad e\in I
\quad\Longrightarrow\quad
m(u)\le C_I\|u\|^2.
\tag{13}
$$

At rank three \(C_I\) is the square of the norm constant in the cited first-moment statement; at rank four the displayed moment constant already has the convention (13). Then

$$
\boxed{
I\cap\sigma_{\mathrm p}(H)=\varnothing
\quad\Longleftrightarrow\quad
\text{some }\delta>0\text{ has }\Lambda_I(\delta)>\delta C_I.
}
\tag{14}
$$

The forward implication follows from (12). The reverse implication follows by testing (2) on any hypothetical eigenvector satisfying (13). Thus a verified lower bound at one nonzero penalty can exclude an entire finite window, provided the moment constant has itself been bounded. An upper bound from a trial vector cannot certify (14).

Neither the qualitative existence of \(C_I\) nor the existence of some successful \(\delta\) supplies a numerical certificate. Their present role is to identify a finite-penalty exclusion target without first constructing the unknown poles.

## Finite physical radius

There is also a necessary inequality using only a compact physical domain. Let \(\chi_R\) be a smooth radial gauge-invariant cutoff equal to one for \(\rho\le R\), vanishing for \(\rho\ge2R\), with

$$
\|\nabla\chi_R\|_\infty\le a_1/R,\qquad
\|\Delta\chi_R\|_\infty\le a_2/R^2.
\tag{15}
$$

The Yukawa matrix satisfies \(V_{\mathrm F}(X)\ge-c_N\rho\), while the quartic bosonic potential is nonnegative. For a normalized eigenvector satisfying (13), cutoff form localization gives

$$
\|\nabla u\|^2\le2(b+c_NC_I).
\tag{16}
$$

One justification starts on compact cutoffs, uses the nonnegative quartic term, and then passes to the limit using the finite moment and the \(H\) form domain. This is the same first-moment-to-kinetic implication already used in the unit. No independent global kinetic bound for arbitrary spectral vectors is presumed.

The actual commutator is

$$
[H,\chi_R]u=-\nabla\chi_R\cdot\nabla u-\tfrac12(\Delta\chi_R)u.
\tag{17}
$$

Thus, writing

$$
\kappa_R=\frac{a_1}{R}\sqrt{2(b+c_NC_I)}
+\frac{a_2}{2R^2},
\tag{18}
$$

the compact vector \(v=\chi_Ru\) obeys

$$
\|v\|^2\ge1-C_I/R,\qquad
\|(H-e)v\|\le\kappa_R,\qquad
m(v)\le C_I.
\tag{19}
$$

Let \(\lambda_1^R(\delta,e)\) be the minimum of (2) over normalized vectors in

$$
\mathcal V_R
=\{v\in D(H):\operatorname{supp}v\subset\{\rho\le2R\}\}.
\tag{20}
$$

This is a compact-domain form with the full physical fiber and gauge constraint. In regular local coordinates its zero extension imposes the \(H^2\) boundary condition appropriate to the residual form. It is not the square of an independently selected second-order Dirichlet Hamiltonian. In particular that latter operator's eigenvectors generally fail to give \(D(H)\) vectors after extension by zero.

For every hypothetical eigenvalue \(e\in I\), (19) implies, when \(R>C_I\),

$$
\boxed{
\lambda_1^R(\delta,e)
\le T_{I,R,\delta}:=
\frac{\delta C_I+\kappa_R^2}{1-C_I/R}.
}
\tag{21}
$$

This is an explicit necessary finite-radius condition for a true point eigenvalue, derived from the full physical eigenstate equation. A certified lower bound exceeding \(T_{I,R,\delta}\) therefore excludes that eigenvalue.

The constant \(c_N\) can be bounded directly by the finite fermion matrix norm. The difficult current constant \(C_I\) remains separate. Neither is replaced by a fitted numerical constant.

## Energy grid and completeness

The Lipschitz inequality (11) also holds for the compact-domain eigenvalue. Let grid points \(e_j\) cover \(I\) with distance at most \(r\), and suppose rigorous lower bounds

$$
\lambda_1^R(\delta,e_j)\ge\ell_j
\tag{22}
$$

are available. Then the finite test

$$
\boxed{
\min_j\sqrt{\ell_j}>r+\sqrt{T_{I,R,\delta}}
\quad\Longrightarrow\quad
I\cap\sigma_{\mathrm p}(H)=\varnothing
}
\tag{23}
$$

follows from (11) and (21). It covers the continuum of energies, including internal thresholds; no energy-spacing hypothesis is present.

At the analytic level this test can eventually separate every empty compact window. If the window is empty, choose \(\delta\) for which \(\Lambda_I(\delta)>\delta C_I\) with strict margin. Domain restriction gives

$$
\lambda_1^R(\delta,e)\ge\lambda_1(\delta,e).
\tag{24}
$$

Choose \(R\) large enough that \(T_{I,R,\delta}\) is below that margin, and then take a sufficiently fine finite grid. The exact compact-domain values satisfy (23). A verified numerical method must still provide lower enclosures accurate enough to retain the margin.

Ordinary Rayleigh–Ritz approximations supply upper enclosures and are insufficient for (22). Neither convergence of a plotted finite-volume level nor its small movement with \(R\) supplies a lower enclosure. Constructing a feasible gauge-singlet lower-bound computation in the full Clifford space remains substantial work.

For the complete high-superspin SU(3) class alone, the accepted polynomial estimate at \(q=1/2\) gives

$$
C_I\le C(1+b)^4.
\tag{25}
$$

It can be used in (18)–(23) as a necessary test for eigenvectors in that class, while the finite-radius minimization remains on the full physical space. Multiplication by \(\chi_R\) is not assumed to preserve superspin: it preserves gauge, ordinary rotation and parity, and all superspin components of the cut vector remain in the test. This also explains why a failed full-space test does not prove that a high-superspin eigenvector exists.

To make the relative cutoff correction small it suffices to have \(R\gg C_I\) and \(\kappa_R^2\ll\delta C_I\). These conditions specify the actual position and residual budgets. They do not determine the penalty needed for an empty window or the size of its positive margin.

## Actual threshold limitation

The criterion has a concrete conditioning issue at an actual positive SU(2) child eigenvalue \(\tau\). In original SU(3) coordinates, the [dressed opening packet](threshold-lap-scaling-obstruction.md#dressed-annular-packet) gives normalized physical vectors \(v_R\) with

$$
\|(H_3-\tau)v_R\|\le C_\tau R^{-2},\qquad
m(v_R)\le C_\tau R,
\tag{26}
$$

for all sufficiently large \(R\). The stated finite-source \(R^{-3}\) remainder is absorbed in the first bound. The genuine output cutoffs put the full physical position on the same annular scale, so the second bound includes the internal and fast components.

Testing (2) and taking \(R=\delta^{-1/5}\) gives, for each fixed actual child level,

$$
\boxed{\lambda_1(\delta,\tau)\le C_\tau\delta^{4/5}.}
\tag{27}
$$

For every fixed \(k\), use \(k\) widely separated annular packets with radii fixed multiples of \(R\). The dressing is local in the center and \(H_3\) is differential, so sufficiently separated packets have disjoint physical supports for both the vectors and their residuals. Min-max gives

$$
\lambda_k(\delta,\tau)\le C_{\tau,k}\delta^{4/5}.
\tag{28}
$$

The constants and onset need not be uniform as the child energy or \(k\) grows. By the elementary squared triangle inequality, the same construction gives a neighborhood estimate

$$
\lambda_k(\delta,e)
\le C_{\tau,k}\delta^{4/5}+2|e-\tau|^2.
\tag{29}
$$

These are actual full-operator upper bounds. No parent eigenvector was used, and these estimates do not imply its existence. If there is no parent eigenvalue at \(\tau\), (6) still says that each quotient \(\lambda_k(\delta,\tau)/\delta\) diverges, but (28) bounds its divergence above by \(C_{\tau,k}\delta^{-1/5}\). Thus arbitrarily many auxiliary levels approaching zero do not diagnose true point spectrum; the bounded slope in (6) is essential.

The same observation makes explicit why a fixed generic penalty is not a guaranteed exclusion test through a child threshold. If (27) is already below \(\delta C_I\), it prevents a successful global lower-bound test at that penalty. Accessing a sufficiently small penalty and its actual slope remains necessary. No lower bound on the penalty spectrum, and no absence conclusion, follows from (27).

## Polynomial certificate route

At rank three the [all-label polynomial moment theorem](su3-all-label-polynomial-decay.md) also gives a finite constant \(C_I^{(2)}\) such that

$$
H_3u=eu,\quad e\in I
\quad\Longrightarrow\quad
\|\rho u\|^2\le C_I^{(2)}\|u\|^2.
\tag{30}
$$

Replacing \(\rho\) in (2) by \(\rho^2=1+|X|^2\) preserves every compactness and slope argument above, with this new moment and constant. It has the useful additional feature that

$$
\widetilde A_{\delta,e}
=(H_3-e)^2+\delta(1+|X|^2)
\tag{31}
$$

is a polynomial in the physical canonical and Clifford generators. Its form interpretation is retained. No second-moment theorem for unrestricted SU(4) is inferred from its first moment.

A possible rigorous lower-bound certificate for (31) is a finite exact identity

$$
(H_3-e)^2+\delta(1+|X|^2)-\ell I
=\sum_j B_j^*B_j
+\sum_a(C_a^*G_a+G_aC_a),
\tag{32}
$$

in the canonical/Clifford algebra, where \(G_a\) are the self-adjoint Gauss generators and the \(B_j,C_a\) are polynomial operators. Coefficients and operator ordering must be verified using the exact commutation relations and normalization. On a physical smooth compact vector \(G_au=0\), every Gauss term has zero expectation, and (32) proves \(\widetilde A_{\delta,e}\ge\ell\).

This lower bound extends to the physical form domain. Indeed finite \(\|\rho u\|\), together with the \(H\) graph, implies finite kinetic form by the argument of (16). Radial cutoffs converge in both the \(H\) graph and the \(\rho\) graph: (17) bounds the cutoff residual. On every compact support, ordinary smoothing followed by compact gauge averaging gives smooth physical approximants in those same graphs. Thus the physical compact smooth core is a form core for (31). No global domain for the individual \(B_j\) on an arbitrary vector is needed to pass the lower inequality to the closure.

Accordingly verified identities (32) at a finite energy grid, with

$$
\min_j\sqrt{\ell_j}>r+\sqrt{\delta C_I^{(2)}},
\tag{33}
$$

exclude point spectrum on the covered interval. This uses a global polynomial identity instead of a large-domain numerical lower enclosure. It retains the full fermion and gauge algebra and does not invoke a bosonic truncation.

No identity with the necessary strict margin has been found here. A finite-degree sum-of-squares search is only a sufficient test; completeness of such a hierarchy in the unbounded canonical algebra is not assumed. A failed search gives no spectral conclusion. The unresolved constant in (30) is also part of a quantitative application. On the admitted high-superspin eigenstate class the existing estimate supplies the polynomial size \(C_I^{(2)}\le C(1+b)^5\), but this restriction does not replace the full Gauss-singlet algebra in (32).

## Relation to the research objective

Equations (6) and (12) provide a direct point-spectrum test for ranks three and four, and (23) supplies an absence certificate that can in principle be checked on a finite physical domain. The same abstract argument applies at any fixed rank once its eigenstate moment bound is available. It does not establish that bound at higher ranks.

An affirmative resolution would still require bounded penalty quotients at energies in arbitrarily high, disjoint positive windows for every fixed rank. A negative resolution would still require a uniform argument excluding all energies above a ceiling at one rank. A finite collection of excluded windows proves neither conclusion.

The present compact-source response estimates do not already provide the bounded quotient in (9): their normalized original-energy residual is not shown to tend to zero at a fixed physical energy with bounded physical moment as \(\delta\downarrow0\). The parameter \(\delta\) is independent of the semiclassical parameter used to move the energy to infinity. Exchanging those limits would lose the tightness required in (7).

The next concrete work on this route is to quantify the relevant \(C_I\) and obtain certified lower bounds for (20), or construct a uniformly tight sequence achieving the \(O(\delta)\) upper bound. No such BFSS value has been produced in this note.
