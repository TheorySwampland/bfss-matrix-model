# Global inertia Hardy estimate

On the entire actual region \(\lambda_3(X)>g\), the first inertia eigenvalue satisfies a Hardy form bound with coefficient \(O(N^{-2})\) on the ordinary Euclidean gradient. Equivalently, its reciprocal has coefficient \(O(N^{-1})\) on the original physical kinetic form. The estimate requires no block labeling, nearest reducible tuple, normal tube, radius cap, or modification of the physical measure.

The mechanism is a positive Laplacian for the regularized logarithm of the low inertia spectrum. An exact commutator identity retains the adjoint Casimir \(2N\) in the negative eigenvector-curvature term. The logarithm of the first two eigenvalues handles their crossings without differentiating either eigenvector. A scalar spectral partition then covers the complete third-eigenvalue region.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [normal sphere obstruction](normal-frame-sphere-obstruction26.md), and [anchored block construction](anchored-block-charge-heat26.md) were read. The root requested a global Hardy mechanism beyond the narrow block tubes. Lacia derived the commutator identity, low-spectrum estimate, and spectral assembly below in coordination with the root. The same existing focused collaborator independently checked the developing identity and low-spectrum constants, then read every paragraph and all 25 displays of the completed source; the [sole review](global-inertia-hardy-review27.md) records that audit. This records shared development without claiming blind discovery. The separate [full-inertia logarithmic determinant calculation](full-inertia-logdet-hardy27.md) is not needed here.

## Physical form and statement

Put \(d=N^2-1\), \(N\ge2\), and use the original nine traceless Hermitian matrices with their trace-orthonormal real coordinates. Write

\[
\begin{gathered}
\mathcal I_X=\sum_{I=1}^9\operatorname{ad}_{X_I}^2,
\qquad
0\le\lambda_1(X)\le\cdots\le\lambda_d(X),\\
\mathcal U_{3,g}=\{X:\lambda_3(X)>g\},
\qquad g>0,
\qquad
T[f]=\frac1{2N}\int\|\nabla_Xf\|^2\,dX.
\end{gathered}
\tag{1}
\]

The inertia omits the kinetic coefficient \(1/N\). Its spectrum on complex traceless matrices is the complexification of its real spectrum on Hermitian matrices. Every integral below uses the original Euclidean measure. The function \(f\) may take values in an arbitrary finite-dimensional Hilbert space, including the entire fermion fiber and an external adjoint factor.

For every \(f\in H_0^1(\mathcal U_{3,g})\), the theorem is

\[
\boxed{
\begin{aligned}
\int_{\mathcal U_{3,g}}\frac{N}{\lambda_1(X)}\|f(X)\|^2\,dX
&\le
\frac{16}{81N}\int_{\mathcal U_{3,g}}\|\nabla_Xf\|^2\,dX
+\frac{5000N}{g}\|f\|^2\\
&=
\frac{32}{81}T[f]+\frac{5000N}{g}\|f\|^2.
\end{aligned}
}
\tag{2}
\]

The singular multiplication integral is interpreted as a nonnegative extended integral; the proof establishes its finiteness for every member of the stated domain. In particular,

\[
\int_{\mathcal U_{3,g}}\frac{\|f\|^2}{\lambda_1}\,dX
\le\frac{32}{81N}T[f]+\frac{5000}{g}\|f\|^2.
\tag{3}
\]

There is no removed boundary at \(\lambda_1=0\) or \(\lambda_2=0\). The only Dirichlet restriction is the boundary of the open region \(\mathcal U_{3,g}\).

## Adjoint identity

Use the complex Hilbert–Schmidt space of traceless matrices and let \(\operatorname{Tr}_{\rm ad}\) denote the trace of an endomorphism of that space. At a fixed tuple, choose a unit Hermitian inertia eigenvector \(t\), with \(\mathcal I_Xt=\lambda t\), and set

\[
A_I=\operatorname{ad}_{X_I},
\qquad A_t=\operatorname{ad}_t,
\qquad C_I=[A_I,A_t]=\operatorname{ad}_{[X_I,t]}.
\tag{4}
\]

Thus \(A_I\) and \(A_t\) are self-adjoint, while \(C_I^*=-C_I\). Matrix-unit completeness gives

\[
\operatorname{Tr}_{\rm ad}A_t^2=2N,
\qquad
\sum_I\|C_I\|_{\rm HS(ad)}^2
=2N\sum_I\|[X_I,t]\|_{\rm HS}^2
=2N\lambda.
\tag{5}
\]

The underlying formula is \(\operatorname{Tr}_{\rm ad}(\operatorname{ad}_u^*\operatorname{ad}_u)=2N\operatorname{Tr}(u^*u)\) for every traceless \(u\). Expanding the commutator on all matrix units proves it; the scalar matrix is annihilated, so removing that summand changes no trace.

The adjoint representation preserves brackets. The eigenvector equation therefore gives an exact identity on the entire color space:

\[
\sum_I[A_I,[A_I,A_t]]
=\operatorname{ad}_{\mathcal I_Xt}
=\lambda A_t.
\tag{6}
\]

Applying the commutator product rule to \(A_t^2\), using \(C_I^*=-C_I\), and expanding the double commutator yields

\[
\boxed{
\sum_I A_I A_t^2 A_I
=\frac12\{\mathcal I_X,A_t^2\}
-\lambda A_t^2+\sum_I C_I^*C_I.
}
\tag{7}
\]

This identity retains the single Casimir \(2N\), without estimating the nine spatial terms separately.

If \(a\) is a Hermitian coordinate direction in the \(I\)-th matrix, direct differentiation also gives

\[
(\partial_{I,a}\mathcal I_X)t
=(\operatorname{ad}_aA_I+A_I\operatorname{ad}_a)t
=-(A_IA_t+C_I)a.
\tag{8}
\]

Indeed \([a,[X_I,t]]=-C_Ia\) and \(A_I[a,t]=-A_IA_ta\). This fixes the signs used below.

## Strong spectral contraction

Let \(P_{\rm s}\) be a spectral projection of \(\mathcal I_X\) supported on eigenvalues at least \(h>0\), and suppose \(0\le\lambda\le h/16\). Define

\[
R_{\rm s}=P_{\rm s}(\mathcal I_X-\lambda)^{-1},
\qquad
0\le R_{\rm s}\le\frac{1}{h-\lambda}P_{\rm s},
\qquad
0\le R_{\rm s}\mathcal I_X
\le\frac{h}{h-\lambda}P_{\rm s}.
\tag{9}
\]

The inverse is only taken on the range of \(P_{\rm s}\). Since \(R_{\rm s}\) commutes with \(\mathcal I_X\), tracing (7) gives

\[
\begin{aligned}
\sum_I\operatorname{Tr}_{\rm ad}R_{\rm s}A_IA_t^2A_I
&=\operatorname{Tr}_{\rm ad}R_{\rm s}\mathcal I_XA_t^2
-\lambda\operatorname{Tr}_{\rm ad}R_{\rm s}A_t^2
+\operatorname{Tr}_{\rm ad}R_{\rm s}\sum_I C_I^*C_I\\
&\le\frac{2N(h+\lambda)}{h-\lambda},\\
\sum_I\operatorname{Tr}_{\rm ad}R_{\rm s}C_IC_I^*
&\le\frac{2N\lambda}{h-\lambda}.
\end{aligned}
\tag{10}
\]

Here \(C_IC_I^*=C_I^*C_I\), and only the negative middle term in the first line was dropped. Summing (8) over a trace-orthonormal Hermitian coordinate basis is precisely the Hilbert–Schmidt trace of its matrix map. The two-term squared-norm inequality consequently proves

\[
\boxed{
\begin{aligned}
S(t;P_{\rm s})
&:=\sum_{\alpha=1}^{9d}
\langle(\partial_\alpha\mathcal I_X)t,
R_{\rm s}(\partial_\alpha\mathcal I_X)t\rangle\\
&\le\frac{4N(h+2\lambda)}{h-\lambda}
\le\frac{24}{5}N.
\end{aligned}
}
\tag{11}
\]

This bound involves no operator norm or radius of \(X\). A repeated strong eigenvalue causes no difficulty.

## Low spectral logarithm

Take \(k\in\{1,2\}\). Consider a compactly supported test whose support satisfies

\[
\lambda_k(X)\le h/16,
\qquad \lambda_{k+1}(X)\ge h.
\tag{12}
\]

The gap is at least \(15h/16\), so an open neighborhood of that support has a separated lowest \(k\)-dimensional spectral cluster. For \(\delta>0\), define

\[
F_{k,\delta}(X)=\sum_{j=1}^k\log(\lambda_j(X)+\delta),
\qquad
W_{k,\delta}(X)=\sum_{j=1}^k\frac1{\lambda_j(X)+\delta}.
\tag{13}
\]

The symmetric cluster function \(F_{k,\delta}\) is smooth, including when its eigenvalues coincide or vanish. It is the trace of the logarithm restricted to the smooth spectral cluster, as may be seen using a local resolvent contour or a smooth cluster frame. No eigenvector choice enters integration by parts.

At a point with distinct eigenvalues choose an orthonormal Hermitian eigenbasis \(t_j\), and put \(V_{ab}=\sum_\alpha|\langle t_a,(\partial_\alpha\mathcal I_X)t_b\rangle|^2\). The elementary bound \(\|\operatorname{ad}_t\|^2\le2\|t\|_{\rm HS}^2\) gives

\[
|\nabla\lambda_a|^2=V_{aa}\le8\lambda_a,
\qquad
V_{ab}\le4(\lambda_a+\lambda_b).
\tag{14}
\]

For the first inequality, differentiate the Rayleigh value \(\sum_I\|[X_I,t_a]\|^2\) at an eigenvector. For the second, the two derivative terms are dual to commutators with \(t_a\) and \(t_b\); their total coordinate-row norm is at most \(\sqrt2(\sqrt{\lambda_a}+\sqrt{\lambda_b})\). Squaring gives the result. The individual eigenvalue gradient bound holds almost everywhere across crossings by Lipschitz continuation.

The full coordinate Laplacian is

\[
\Delta_X\mathcal I_X
=2\sum_{I,a}\operatorname{ad}_{t^a}^2
=36N\,I_{\rm ad}.
\tag{15}
\]

Eigenvalue differentiation, with cancellation of the internal divided differences, yields

\[
\begin{aligned}
\Delta F_{k,\delta}
={}&36N W_{k,\delta}
-\sum_{a\le k}\frac{V_{aa}}{(\lambda_a+\delta)^2}\\
&-2\sum_{a<b\le k}
\frac{V_{ab}}{(\lambda_a+\delta)(\lambda_b+\delta)}
-2\sum_{\substack{a\le k\\b>k}}
\frac{V_{ab}}{(\lambda_a+\delta)(\lambda_b-\lambda_a)}.
\end{aligned}
\tag{16}
\]

The internal pair term uses
\([(\lambda_a+\delta)^{-1}-(\lambda_b+\delta)^{-1}]/(\lambda_a-\lambda_b)
=-[(\lambda_a+\delta)(\lambda_b+\delta)]^{-1}\).
Consequently (16) extends across low-cluster crossings. The strong sum is independent of the chosen basis in repeated strong eigenspaces.

For each \(a\le k\), the sum over \(b>k\) in (16), before its factor \((\lambda_a+\delta)^{-1}\), is (11) with the strong spectral projection. The diagonal term is at most \(8W_{k,\delta}\) by (14). The single internal pair for \(k=2\) costs at most another \(8W_{k,\delta}\); for \(k=1\) it is absent. Hence, for \(N\ge2\),

\[
\boxed{
\begin{aligned}
\Delta F_{k,\delta}
&\ge\left(\frac{132}{5}N-8k\right)W_{k,\delta}
\ge18N W_{k,\delta},\\
|\nabla F_{k,\delta}|^2
&\le k\sum_{a\le k}
\frac{|\nabla\lambda_a|^2}{(\lambda_a+\delta)^2}
\le8k W_{k,\delta}\le16W_{k,\delta}.
\end{aligned}
}
\tag{17}
\]

These are pointwise estimates wherever (12) holds. Smoothness of the cluster function extends the calculation to all its crossings.

## Local Hardy form

Set \(\phi_{k,\delta}=\exp[-(9N/16)F_{k,\delta}]\). Then

\[
-\frac{\Delta\phi_{k,\delta}}{\phi_{k,\delta}}
=\frac{9N}{16}\Delta F_{k,\delta}
-\frac{81N^2}{256}|\nabla F_{k,\delta}|^2
\ge\frac{81N^2}{16}W_{k,\delta}.
\tag{18}
\]

The scalar ground-state identity, applied componentwise, is

\[
\int\|\nabla f\|^2\,dX
=\int\phi_{k,\delta}^2
\left\|\nabla\left(\frac f{\phi_{k,\delta}}\right)\right\|^2\,dX
+\int\left(-\frac{\Delta\phi_{k,\delta}}{\phi_{k,\delta}}\right)
\|f\|^2\,dX.
\tag{19}
\]

The test is compactly supported in the separated-cluster neighborhood, so there is no boundary term. For fixed \(\delta>0\), the positive scalar function and its derivatives are bounded on that compact neighborhood. Approximation therefore extends (19) to compactly supported \(H^1\) tests there. The lower bound (18) is only required where the test is nonzero.

Monotone convergence as \(\delta\downarrow0\) proves the one-low and two-low inequalities

\[
\boxed{
\int\left(\sum_{a=1}^k\frac1{\lambda_a}\right)\|f\|^2\,dX
\le\frac{16}{81N^2}\int\|\nabla f\|^2\,dX,
\qquad k=1,2,
}
\tag{20}
\]

under (12). No neighborhood of a reducible point is deleted: for every positive \(\delta\), the auxiliary function is smooth at all zero eigenvalues inside its cluster.

## Global spectral assembly

Choose a smooth nondecreasing function \(\vartheta:[0,\infty)\to[0,\pi/2]\), zero on \([0,1]\), equal to \(\pi/2\) on \([2,\infty)\), with \(|\vartheta'|\le2\). Such a transition exists because \(\pi/2<2\). On \(\mathcal U_{3,g}\) put

\[
\begin{gathered}
\theta_2(X)=\vartheta(32\lambda_2(X)/g),
\qquad
\theta_1(X)=\vartheta(1024\lambda_1(X)/g),\\
\chi_2=\cos\theta_2,\qquad
\chi_1=\sin\theta_2\cos\theta_1,\qquad
\chi_0=\sin\theta_2\sin\theta_1,
\qquad
\chi_0^2+\chi_1^2+\chi_2^2=1.
\end{gathered}
\tag{21}
\]

These gauge-invariant functions are locally Lipschitz. This regularity suffices for the exact scalar IMS identity. Their nonzero supports satisfy:

* \(\chi_2\ne0\) implies \(\lambda_2<g/16\), so (20) uses \(k=2\) and \(h=g\).
* \(\chi_1\ne0\) implies \(\lambda_2>g/32\) and \(\lambda_1<g/512\), so (20) uses \(k=1\) and \(h=g/32\).
* \(\chi_0\ne0\) implies \(\lambda_1>g/1024\), where \(N/\lambda_1<1024N/g\).

The closed supports may meet these cutoff values. Condition (12) allows equality in both bounds, while the cluster remains separated by \(15h/16\). Thus each compact supported product has an open separated-cluster neighborhood where the regularized logarithm is smooth. Its ground-state identity only requires the pointwise estimate on the support. No cutoff endpoint creates an additional boundary.

The exact angular cancellation gives
\(\sum_{j=0}^2|\nabla\chi_j|^2
=|\nabla\theta_2|^2+\sin^2\theta_2|\nabla\theta_1|^2\).
Using (14) on the transition bands gives

\[
\begin{aligned}
|\nabla\theta_2|^2
&\le(64/g)^2(8g/16)=2048/g,\\
|\nabla\theta_1|^2
&\le(2048/g)^2(8g/512)=65536/g,\\
\sum_{j=0}^2|\nabla\chi_j|^2&\le67584/g.
\end{aligned}
\tag{22}
\]

For \(f\in C_c^\infty(\mathcal U_{3,g})\), apply (20) to \(\chi_2f\) and \(\chi_1f\), and the scalar bound to \(\chi_0f\). Adding the unused nonnegative gradient of \(\chi_0f\), then using IMS, proves

\[
\begin{aligned}
\int\frac{N}{\lambda_1}\|f\|^2\,dX
&\le\frac{16}{81N}
\sum_{j=0}^2\int\|\nabla(\chi_jf)\|^2\,dX
+\frac{1024N}{g}\|f\|^2\\
&\le\frac{16}{81N}\int\|\nabla f\|^2\,dX
+\left(\frac{16\cdot67584}{81Ng}
+\frac{1024N}{g}\right)\|f\|^2\\
&\le\frac{16}{81N}\int\|\nabla f\|^2\,dX
+\frac{5000N}{g}\|f\|^2.
\end{aligned}
\tag{23}
\]

The final inequality uses \(N\ge2\) and
\(1024+16\cdot67584/(81N^2)\le1024+270336/81<5000\).
This proves (2) on the complete compact core of the actual third-eigenvalue region.

## Domain and scope

The proof is componentwise before any gauge restriction. It therefore applies to singlets, adjoint multiplicity vectors, and arbitrary complete fermion coefficients. It removes no fermion states and changes no trace normalization.

Approximate a vector in \(H_0^1(\mathcal U_{3,g})\) by compactly supported smooth tests. The right side of (23) converges in the original kinetic form norm. Lower semicontinuity of the nonnegative multiplication form, or an almost-everywhere subsequence followed by Fatou's lemma, proves (2) on the full Dirichlet kinetic domain. If equivariance is required, gauge averaging preserves the supports in this invariant open set and their convergence. The original Hamiltonian Dirichlet form domain is contained in this kinetic domain by the established componentwise confinement estimate.

The estimate also supplies density away from the zero-inertia set. Choose a smooth scalar cutoff \(\eta\), zero on \([0,1]\), one on \([4,\infty)\), with \(|\eta'|\le1\), and let \(\kappa_\epsilon(X)=\eta(\lambda_1(X)/\epsilon^2)\). Almost everywhere, (14) gives

\[
|\nabla\kappa_\epsilon|^2
\le\frac{128}{\lambda_1}
\mathbf1_{\{\epsilon^2<\lambda_1<4\epsilon^2\}}.
\tag{24}
\]

For every form vector, (3) and absolute continuity of its inverse-inertia integral imply \(\int|\nabla\kappa_\epsilon|^2\|f\|^2\to0\). Dominated convergence controls the other gradient term, so \(\kappa_\epsilon f\to f\) in the original kinetic form. For a compact core vector, all physical multiplication coefficients are bounded on its support; the quartic, mass, and signed Yukawa forms therefore converge as well. Approximate each cutoff product inside its positive-inertia support by smooth tests, averaging over the gauge group when required. A diagonal approximation gives density of the smooth core away from \(\lambda_1=0\) in the complete source Hamiltonian Dirichlet form domain on \(\mathcal U_{3,g}\). These cutoffs impose no additional physical Dirichlet boundary.

The zero-inertia set is algebraic and has Lebesgue measure zero. Indeed its determinant is a polynomial nonzero at an irreducible \(N\)-dimensional spin tuple. The proof does not rely on removing that set; its regularization and closure establish the inverse-eigenvalue integrability directly.

For fixed \(g>0\), (2) has a constant coefficient on \(T\) and an \(O(N)\) scalar remainder. It is thus stronger than an \(o(N)\) kinetic allowance and an \(o(N^3)\) scalar allowance for \(N/\lambda_1\). If a separate charge-frame result supplies a row bound proportional to \(N\log N/\lambda_1\), (3) gives

\[
\frac1{2N}\int
\frac{C N\log N}{\lambda_1}\|f\|^2\,dX
\le\frac{16C\log N}{81N}T[f]
+\frac{2500C\log N}{g}\|f\|^2.
\tag{25}
\]

Equation (25) is conditional on that frame estimate. The Hardy theorem constructs no such frame, supplies no auxiliary label entropy, and proves no heat comparison. An extra unbounded factor \(\log(1/\lambda_1)\) in a singular row is not covered by (25).

The estimate is global on \(\mathcal U_{3,g}\), including its intermediate second-eigenvalue band and all reducible points inside the region. It does not control \(\lambda_3\le g\), glue across the Dirichlet boundary \(\lambda_3=g\), or assert a Gibbs probability for this region. No unrestricted charged-to-singlet heat ratio, rank limit, mass-removal limit, or low-temperature coefficient is claimed.
