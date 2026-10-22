# Large-mass expansion

The normalized free fermion covariance has only finitely many integrable powers under the exact free singlet holonomy measure: its \(r\)-th norm moment is finite exactly when \(r<17\), at every rank \(N\ge2\). The scalar mass does not improve this threshold. Thus a constructive expansion that bounds each fermion contraction by that covariance norm before integrating the gauge variable loses its majorant at sufficiently high order. Exact unnormalized fermion insertion traces remain regular; this is a failure of a particular bound, not divergence of the physical trace or a proof that its perturbation series is not Borel summable.

The [entry](../ENTRY.md) was read in full. This note retains the Hamiltonian, canonical fermions, ordinary singlet trace and scalar regulator in the [problem](../input/21-bfss-low-temperature-energy.md). It continues the [large-mass envelope](scalar-mass-laplace.md#large-mass-boundary-value), which establishes a common asymptotic boundary value without establishing a limit at any fixed mass. The old [constructive source check](../../bfss-low-temperature-energy/msg/quantum-planar-source21.md) and [rank-two twisted character theorem](../../bfss-low-temperature-energy/work/twisted-character-positivity.md) are used within their stated scope. The new deductions below have not undergone independent review.

## Physical expansion parameter

Write \(H_N=T_N+V_N+F_N\), where \(V_N\ge0\) is the prescribed commutator quartic and \(F_N\) is the Yukawa term. Under the unitary dilation \(X=m^{-1/2}Y\),

\[
H_{N,m}\simeq m\left[H_N^{\mathrm{osc}}+\sqrt g\,F_N+gV_N\right],
\qquad
H_N^{\mathrm{osc}}=T_N+\frac N2\sum_I\operatorname{Tr}Y_I^2,
\qquad g=m^{-3}.
\tag{1}
\]

The interaction operators on the right are evaluated at \(Y\). The canonical fermions and the singlet constraint are unchanged. Therefore the actual partition function is

\[
Z_{N,m}(\beta)=\mathcal Z_N(g,\tau),
\qquad
\mathcal Z_N(g,\tau)
=\operatorname{Tr}_{\mathrm{singlet}}
e^{-\tau(H_N^{\mathrm{osc}}+\sqrt g F_N+gV_N)},
\qquad \tau=\beta m.
\tag{2}
\]

This is a coupled limit in two parameters: \(g\downarrow0\) while \(\tau=\beta g^{-1/3}\uparrow\infty\). A summability statement at each fixed \(\tau\) does not by itself supply a common allowed mass range; its domain and constants must be controlled on the curve in (2). At any chosen fixed \(m,\beta>0\), however, \(\tau\) is fixed as rank increases. No interchange of the prescribed thermal limits is involved in this observation.

The free Hamiltonian has zero fermion energy. Its exact reference trace is

\[
\mathcal Z_N(0,\tau)
=e^{-\frac92(N^2-1)\tau}\mathcal D_N(e^{-\tau}),
\qquad
\mathcal D_N(q)
=\int_{SU(N)}
\frac{\det(1+\operatorname{Ad}U)^8}
{\det(1-q\operatorname{Ad}U)^9}\,dU,
\quad0\le q<1.
\tag{3}
\]

Both determinants in (3) act on the complexified traceless adjoint space. Paired root eigenvalues make their displayed ratio nonnegative, and the denominator is strictly positive. At \(q=0\), \(\mathcal D_N(0)\) is the full fermion-singlet multiplicity. The fermions cannot be replaced by one chosen invariant vacuum in this reference trace.

## Exact covariance threshold

Normalize the positive reference measure in (3):

\[
d\mu_{N,q}(U)
=\mathcal D_N(q)^{-1}
\frac{\det(1+\operatorname{Ad}U)^8}
{\det(1-q\operatorname{Ad}U)^9}\,dU.
\tag{4}
\]

Away from the zero set of the numerator, define

\[
\kappa(U)=\left\|(1+\operatorname{Ad}U)^{-1}\right\|.
\tag{5}
\]

Its value on the measure-zero singular set may be taken as \(+\infty\). This is the norm entering the normalized free fermion covariance; it is not a measured observable of the interacting Gibbs state.

**Proposition.** For every fixed \(N\ge2\), \(0\le q<1\), and real \(r\ge0\),

\[
\boxed{\quad
\int\kappa(U)^r\,d\mu_{N,q}(U)<\infty
\quad\Longleftrightarrow\quad r<17.
\quad}
\tag{6}
\]

**Proof.** Let \(e^{i\alpha_1},\ldots,e^{i\alpha_N}\) be the eigenvalues of \(U\), with determinant one, and put \(\alpha_{ab}=\alpha_a-\alpha_b\). The character and covariance factors are

\[
\begin{aligned}
\det(1+\operatorname{Ad}U)^8
&=2^{8(N-1)}\prod_{a<b}|1+e^{i\alpha_{ab}}|^{16},\\
\kappa(U)
&=\max\left\{\frac12,\max_{a<b}|1+e^{i\alpha_{ab}}|^{-1}\right\}.
\end{aligned}
\tag{7}
\]

For fixed \(N,q\), the inverse bosonic denominator is bounded above and below by strictly positive constants. The Weyl density is a bounded nonnegative constant multiple of \(\prod_{a<b}|1-e^{i\alpha_{ab}}|^2\).

For \(r>0\), bound the maximum in (7), raised to the \(r\)-th power, by the sum of the corresponding powers. In each root summand, retain its own factor \(|1+e^{i\alpha_{ab}}|^{16-r}\) and bound the remaining character and Weyl factors above. Integration in the root-difference coordinate is finite if \(16-r>-1\). Integration in all other torus coordinates is over a compact set. This proves finiteness for \(0<r<17\); \(r=0\) follows from normalization. Intersections of several antipodal root hypersurfaces cause no additional loss in this upper bound.

For the converse, choose a regular torus patch with exactly one root difference equal to \(\pi\) modulo \(2\pi\), all eigenvalues distinct, and no other antipodal pair. Such a patch exists for every \(N\ge2\); after choosing the relative phases, a common shift enforces determinant one without changing any root difference. In a transverse coordinate \(\delta=\alpha_{ab}-\pi\), every other factor is bounded above and below by positive constants. The local integrand times torus volume is consequently comparable to

\[
|\delta|^{16-r}\,d\delta\,d\alpha_{\mathrm{tan}}.
\tag{8}
\]

It is nonintegrable for \(r\ge17\), logarithmically at equality. This proves (6). \(\square\)

The constants in the finite cases of (6) are not asserted to be uniform in rank. The failure in the divergent cases occurs separately at every rank and at \(q=0\), so taking the scalar mass arbitrarily large does not remove it.

## Rank-two normalization

For an explicit check, use

\[
U_\theta=\operatorname{diag}(e^{i\theta/2},e^{-i\theta/2}),
\qquad0\le\theta\le2\pi,
\qquad dU_{\mathrm{class}}=\frac1\pi\sin^2(\theta/2)\,d\theta.
\tag{9}
\]

The two rotating real color directions contain sixteen complex fermions \(c_\alpha\), while the neutral color contributes a factor \(256\). With \(\mathsf n=\sum_\alpha c_\alpha^\dagger c_\alpha\), the gauge action is \(e^{i\theta(\mathsf n-8)}\), and hence

\[
\chi_F(\theta)
=256e^{-8i\theta}(1+e^{i\theta})^{16}
=2^{24}\cos^{16}(\theta/2).
\tag{10}
\]

For a fixed root species and noncoincident ordered Euclidean times, the zero-Hamiltonian contraction is

\[
\frac{\operatorname{Tr}_{\mathcal F}(U_F(\theta)c_\alpha c_\alpha^\dagger)}
{\chi_F(\theta)}
=\frac1{1+e^{i\theta}},
\qquad
\kappa(U_\theta)=\frac1{2|\cos(\theta/2)|}.
\tag{11}
\]

The oppositely ordered contraction has numerator \(e^{i\theta}\) and the same absolute value. The neutral modes have covariance norm \(1/2\). Near \(\theta=\pi\), the Haar density in (9) is nonzero, \(\chi_F(\pi+\delta)=256\delta^{16}(1+O(\delta^2))\), and \(\kappa(U_{\pi+\delta})\sim|\delta|^{-1}\). This reproduces (8) with all factors fixed.

At \(q=0\), the entire moment has the exact expression

\[
\int\kappa(U)^r\,d\mu_{2,0}(U)
=2^{-r}
\frac{\mathrm B\!\left(\frac32,\frac{17-r}{2}\right)}
{\mathrm B\!\left(\frac32,\frac{17}{2}\right)},
\qquad0\le r<17.
\tag{12}
\]

Here \(\mathrm B\) is Euler's beta function. The same integral at \(r=0\), before normalization, gives \(\mathcal D_2(0)=256\,16!/(8!9!)=366080\). For \(q>0\), the additional oscillator factor is smooth and strictly positive at \(\theta=\pi\), so it changes the finite value without changing the threshold.

## Consequence for an expansion bound

The free inverse Euclidean derivative gives the same obstruction. In a root direction, with circumference \(\tau\), the half-integer frequencies shifted by holonomy are

\[
\frac{i}{\tau}(2\pi r-\alpha_{ab}),
\qquad r\in\mathbb Z+\frac12,
\qquad
\|D_{ab}^{-1}\|
=\frac{\tau}{\operatorname{dist}(\alpha_{ab},\pi+2\pi\mathbb Z)}.
\tag{13}
\]

The shifted spectrum is also written directly in [Anagnostopoulos–Hanada–Nishimura–Takeuchi, arXiv:0707.4454, equations (3) and (5)](https://arxiv.org/pdf/0707.4454). Equation (13) follows by taking the smallest modulus of those eigenvalues. Antiperiodicity excludes a zero mode at trivial holonomy; it does not exclude one over the full gauge integral. Scalar boson mass does not enter \(D_{ab}\).

For example, suppose an order with \(k\) free fermion contractions is bounded by replacing their determinant or ordered trace by a constant times \(\kappa(U)^k\), and only then averaging against (4). Its proposed nonnegative majorant is infinite for \(k\ge17\). A Yukawa term contains two fermion fields, so the direct \(n\)-vertex Wick norm estimate has \(n\) contractions; after bosonic parity removes odd orders, \(n=18\) is already beyond (6). This identifies the failure of that norm estimate. It does not assert divergence of the corresponding coefficient, and it does not exclude a determinant estimate which preserves the cancellations described next.

For every fixed product \(A\) of actual fermion operators,

\[
\operatorname{Tr}_{\mathcal F}(U_F(U)A)
\tag{14}
\]

is a continuous finite-dimensional character insertion on the compact gauge group. At rank two it is a finite trigonometric polynomial in \(\theta\). Writing it as \(\chi_F(U)\) times a normalized Wick determinant introduces artificial denominators; the exact determinant cancels their excess poles. In particular the singularity in (6) is absent from (14). Keeping such unnormalized insertions or their equivalent Grassmann minors avoids this particular artificial pole; no adequate uniform-in-rank estimate for them is proved here.

The old [actual rank-two character theorem](../../bfss-low-temperature-energy/work/twisted-character-positivity.md#uniform-remainder-and-positivity) gives a further precise restriction on relative expansions. For fixed \(\beta>0\), its exact interacting twisted trace at the involution obeys

\[
\frac{\Phi_{2,m,\beta}(U_\pi)}{Z_{\mathrm{osc}}(\pi)}
=771008958720\,\frac{\beta^8}{m^{16}}+O_\beta(m^{-18})>0
\tag{15}
\]

for sufficiently large mass, while \(\chi_F(\pi)=0\). Thus the ratio \(\Phi_{2,m,\beta}(U_\theta)/(Z_{\mathrm{osc}}(\theta)\chi_F(\theta))\) is unbounded as \(\theta\to\pi\), even at any fixed mass in that regime. An expansion of its logarithm or a relative error bound uniform over every holonomy cannot be based on closeness to one. The original theorem is an integrated character result; no pathwise sign conclusion is inferred here.

## Constructive theorem applicability

[Erbin–Lahoche–Tamaazousti, arXiv:1904.05933v2, Proposition 1 and equation (II.29)](https://arxiv.org/pdf/1904.05933v2) treats pure quartic bosonic or fermionic vector fields, including one-dimensional models. In its notation, translated here to \(M\) components, the displayed cardioid has size

\[
|u|\le\frac{C}{M\lambda_0^2}\cos^2\!\left(\frac{\arg u}{2}\right),
\qquad \lambda_0^2=\|\mathcal W\|.
\tag{16}
\]

Definition 1 requires a strictly positive quartic pair tensor. Equations (III.132)–(III.133) use the untwisted antiperiodic fermion spectrum. The theorem includes neither the mixed Yukawa interaction nor the singlet Haar integral. Its rank-independent Proposition 2 concerns Gaussian-disordered SYK couplings. These hypotheses do not hold for the requested deterministic BFSS trace.

The component loss can be checked against the BFSS scaling directly. In the canonical bosonic coordinates \(y_I^a=\sqrt N Y_I^a\), let \(S_{IJ,c}\), \(I<J\), be the real symmetric pair matrix specified by

\[
(S_{IJ,c})_{(I,a),(J,b)}
=(S_{IJ,c})_{(J,b),(I,a)}=\frac12 f^{abc},
\tag{17}
\]

with all other entries zero. The color identity \(\sum_{a,b}f^{abc}f^{abd}=2N\delta_{cd}\) gives

\[
\langle S_{IJ,c},S_{KL,d}\rangle_{\mathrm{HS}}
=N\delta_{IK}\delta_{JL}\delta_{cd},
\qquad
\mathsf W_N=\frac1N\sum_{I<J,c}|S_{IJ,c}\rangle\langle S_{IJ,c}|,
\qquad \|\mathsf W_N\|=1.
\tag{18}
\]

Indeed \(\mathsf W_N\) is the orthogonal projection onto their span, of dimension \(36(N^2-1)\). The actual quartic is

\[
V_N(Y)
=\frac1{2N}\sum_{I<J,c}(y^{\mathsf T}S_{IJ,c}y)^2
=\frac12\langle y\otimes y,\mathsf W_N(y\otimes y)\rangle.
\tag{19}
\]

Thus even this favorable positive pair representation has \(M=9(N^2-1)\) while its pair norm stays of order one. The component-count factor in (16), if a suitable extension otherwise applied, would still give a domain of order \(N^{-2}\) in \(g\), rather than a fixed positive domain. It also has a large kernel. More intrinsically, nonzero commuting configurations have \(V_N=0\), excluding any strictly positive pair tensor representation of that same quartic. The added scalar quadratic term does not repair this hypothesis. These are applicability checks, not a proof that a specialized matrix expansion must suffer the same rank loss.

There are constructive theorems with the desired rank scaling in different models. [Lionni–Rivasseau, arXiv:1609.05018, Theorem 2](https://arxiv.org/pdf/1609.05018) states a rank-independent cardioid, Borel summability and uniform convergence to the planar free energy for the single complex quartic matrix integral. That model has no Euclidean time, mixed Yukawa term or thermal singlet projection. It shows what a genuine constructive planar theorem can prove, but does not supply the missing BFSS comparison.

## Remaining target

A large-mass planar theorem still requires a construction which retains the exact unnormalized fermion insertions, controls their Haar integral and rank scaling, and has a domain including \(g=m^{-3}\) at \(\tau=\beta m\). It must prove convergence of the connected rank-normalized quantities, not only a finite-rank summability statement. No such theorem is established by the checked sources or by (6).

The present result rules out an all-order holonomy-integrated majorant made solely from powers of the normalized free covariance. It establishes neither true nonanalyticity of the physical coupling curve nor a failure of Borel summability. The prescribed fixed-positive-mass energy limit, mass removal and exact low-temperature coefficient remain unresolved.

The subsequent [positive integrated insertion form](free-fermion-insertion.md) retains the unnormalized traces and supplies Gram bounds without a fermion-dimension loss. The [free interaction coefficient](free-interaction-coefficient.md) additionally uses the gauge constraint and oscillator KMS identity to prove an \(O(N^2)\) bound for the first complete BFSS interaction coefficient, with normalized value \(51/5+O(e^{-\tau})\) uniform in rank. The [effective fermion calculation](large-mass-effective-fermion.md) identifies the same coefficient in the actual fixed-rank thermal trace with a controlled rank-dependent remainder. Higher connected bounds and a common nonzero-coupling domain remain missing.
