# Root-cluster entropy

This note removes Gaussianity and allows correlations within prescribed clusters of roots in the [slow Gaussian entropy obstruction](slow-gaussian-entropy.md). Each cluster carries an arbitrary real, normalized, torus-invariant pure wavefunction. Different clusters remain independent, and the whole reduced density matrix shares this conditional bosonic field. Arbitrary slow-coordinate mixtures and slow–fermion entanglement are retained.

An uncertainty estimate and a torus-character argument for quartic paths give a complete comparison trace of order \(\exp(CN^2\beta^{-3})\), provided the number of same-cluster incident root pairs is \(o(N^3)\). It suffices that the largest cluster degree at any color is \(o(N)\). Consequently the planar entropy at energy density \(u\) is at most \(C_Su^{3/4}\) in this larger actual-singlet trial class, with the rank limit taken before removal of the scalar mass. The argument needs no Wick theorem. It does not bound the unrestricted BFSS spectrum or allow independent bosonic labels at the same slow coordinate.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [adaptive calculation](adaptive-gaussian-entropy.md), and [reviewed slow comparison](slow-gaussian-review.md) fix the conventions. The complete extension, including its quantitative correlation-density corollary, passed the [independent review](root-cluster-review.md); a separate reviewer checked partial-root uncertainty, complex covariance, and the four-cycle torus-character argument.

## Actual trial class

Fix \(N\ge2\) and \(m>0\). Use the trace-free ordered chamber \(\mathcal W_N\), Vandermonde \(\Delta(\lambda)\), and fixed torus-neutral fermion space \(\mathcal F_N^T\) from the slow Gaussian note. The reduced Hilbert space is

\[
\mathcal H_{\rm red}=L^2(\mathcal W_N,d\lambda)\otimes\mathcal F_N^T,
\qquad
\omega_{ab}=\lambda_b-\lambda_a>0\quad(a<b).
\tag{1}
\]

Partition the positive roots, viewed as unordered edges \(\{a,b\}\) of the complete color graph, into disjoint clusters \(\mathscr C\). The partition is fixed as the slow eigenvalues vary, but may depend on rank and mass. For each root, let \(q_{ab}\in\mathbb R^{16}\) be its orthonormal real coordinates in the eight transverse matrices. Its raw complex matrix-entry vector is \(z_{ab}\in\mathbb C^8\), with

\[
z_{ab}=(q_{ab}^{\rm R}+i q_{ab}^{\rm I})/\sqrt2,
\qquad
|q_{ab}|^2=2|z_{ab}|^2.
\tag{2}
\]

The sign of the imaginary root generator is immaterial. For each cluster \(\mathcal C\in\mathscr C\), choose a smooth field of real normalized Schwartz functions \(u_{\mathcal C,\lambda}\) on its \(16|\mathcal C|\) real coordinates. Require invariance under the full diagonal gauge torus:

\[
u_{\mathcal C,\lambda}
\bigl((e^{i(\theta_a-\theta_b)}z_{ab})_{\{a,b\}\in\mathcal C}\bigr)
=u_{\mathcal C,\lambda}\bigl((z_{ab})_{\{a,b\}\in\mathcal C}\bigr),
\qquad \sum_a\theta_a=0.
\tag{3}
\]

Smoothness here is local in \(\lambda\) with values in the Schwartz space. This gives all coordinate moments, derivatives, and orbital derivatives needed on a compact regular base support. Arbitrary entanglement among the roots of a cluster and arbitrary spatial correlations are allowed. No Gaussian shape or individual-root factorization inside a cluster is imposed.

Let \(c_\lambda\) be a real normalized centered Schwartz wavefunction in the transverse Cartan coordinates, independent of all clusters and smooth in the same sense. The common transverse field is

\[
b_\lambda(Y)=c_\lambda(C)\prod_{\mathcal C\in\mathscr C}u_{\mathcal C,\lambda}(q_{\mathcal C}).
\tag{4}
\]

It is real, normalized, and torus invariant. The cluster factors and the Cartan factor are pure; mixed cluster bosons would carry additional entropy and are not covered by (4). A partition into singleton edges recovers arbitrary independent phase-invariant pure root wavefunctions.

For \(f\in\mathcal H_{\rm red}\), the physical map remains

\[
(\mathcal I_bf)(g\Lambda g^{-1},gYg^{-1})
=c_N^{-1/2}\Delta(\lambda)^{-1}
U_F(g)b_\lambda(Y)f(\lambda).
\tag{5}
\]

The torus conditions make it well-defined, and the coarea formula gives an exact singlet isometry. Thus an arbitrary density matrix \(\rho\) on the reduced space produces a physical singlet density \(\widehat\rho=\mathcal I_b\rho\mathcal I_b^*\) with

\[
S(\widehat\rho)=S(\rho).
\tag{6}
\]

As in the preceding note, define \(H_b\) by closing the pulled-back physical quadratic form on \(C_c^\infty(\mathcal W_N;\mathcal F_N^T)\). The local Schwartz hypotheses give finite physical form energy on this dense core. Its closure embeds in the original form domain. Every statement below is about this specified closure; no additional collision-boundary domain is assumed.

## Root uncertainty

Fix one root and suppress its labels. All expectations in this section are taken in its full normalized cluster state. The root marginal may be mixed. Let

\[
t=\left\langle\frac{|p|^2}{2N}\right\rangle,
\qquad p=-i\nabla_q.
\tag{7}
\]

The partial root kinetic energy is positive: a normalized cluster wavefunction cannot be constant in all coordinates of one root. Integrating the other roots out of the torus-invariant cluster law makes this root's marginal phase invariant, because its torus character can attain every phase. Hence \(\langle q\rangle=0\). For any real vector \(v\), the uncertainty inequality in the full cluster state and the directional kinetic bound give

\[
\operatorname{Var}(v\cdot q)\operatorname{Var}(v\cdot p)
\ge\frac{|v|^4}{4},
\qquad
\operatorname{Var}(v\cdot p)\le2Nt|v|^2.
\tag{8}
\]

Consequently the real position covariance satisfies

\[
\boxed{\operatorname{Cov}(q)\ge\frac1{8Nt}1_{16}.}
\tag{9}
\]

For the complex covariance \(C=\mathbb E(zz^*)\), equation (2) then gives

\[
\boxed{C\ge\frac1{8Nt}1_8.}
\tag{10}
\]

Indeed, the real and imaginary parts of \(w^*z\) are real linear forms in \(q\), each with coefficient-vector norm \(|w|/\sqrt2\). Apply (9) to both and add. Phase invariance also gives \(\mathbb E z=0\) and \(\mathbb E(zz^{\mathsf T})=0\). The Hermitian matrix \(C\) need not be real; no such assumption will be made.

The stronger trace uncertainty needed for the quadratic energy follows by summing the sixteen coordinate uncertainty inequalities and using Cauchy–Schwarz:

\[
\langle|q|^2\rangle\langle|p|^2\rangle
\ge\frac{16^2}{4}=64,
\qquad
\langle|q|^2\rangle\ge\frac{32}{Nt}.
\tag{11}
\]

Let \(\widehat n^F\) be the root's background fermion excitation number, with spectrum in \(\{0,\ldots,16\}\). Its quadratic bosonic energy and background fermion term therefore satisfy

\[
t+\frac{N\omega^2}{2}\langle|q|^2\rangle
-8\omega+\omega\widehat n^F
\ge t+\frac{16\omega^2}{t}-8\omega+\omega\widehat n^F
\ge\frac{t}{16}\widehat n^F.
\tag{12}
\]

To check the last inequality, put \(x=\omega/t\). For \(0\le n\le8\), the minimum of \(1+16x^2-8x+xn\) over \(x\ge0\) is \(n(16-n)/64\ge n/8\). For \(8\le n\le16\), its minimum is \(1\ge n/16\). Since the number operator has that spectral range, the same inequality holds on the fermion fiber. The negative background ground energy has been kept throughout; no vacuum subtraction is introduced.

## Quartic path

Let \(Z_I\) denote the zero-diagonal transverse matrices. Set

\[
W_b(\lambda)
=\frac N2\sum_{2\le I<J\le9}
\mathbb E_{b_\lambda}\|[Z_I,Z_J]\|_{\rm HS}^2
\ge0.
\tag{13}
\]

For two independent centered complex vectors \(z,w\) with covariance matrices \(C,D\), independence alone gives

\[
\mathbb E\sum_{I<J}|z_Iw_J-z_Jw_I|^2
=\operatorname{Tr}C\operatorname{Tr}D-\operatorname{Tr}(CD).
\tag{14}
\]

No fourth moment of one vector appears in (14). The right side is a positive bilinear form on positive semidefinite matrices: \((\operatorname{Tr}D)1-D\ge0\), so its trace against any \(C\ge0\) is nonnegative. Thus, if \(C\ge c1_8\) and \(D\ge d1_8\),

\[
\operatorname{Tr}C\operatorname{Tr}D-\operatorname{Tr}(CD)
\ge cd(8^2-8)=56cd.
\tag{15}
\]

An off-diagonal output \([Z_I,Z_J]_{ab}\), \(a\ne b\), is a sum over paths \(a\to c\to b\), with \(c\ne a,b\). Call a path clean when its two roots belong to different clusters, and dirty otherwise. A clean path has independent root marginals, so (14)–(15) apply to its squared norm. When a matrix entry uses the reverse root orientation, its covariance is conjugated; (10) and (15) are unchanged.

A clean path is orthogonal in expectation to every distinct path with the same output. Indeed, the cross term between paths through \(c\) and \(d\), with \(c\ne d\), has the four signed torus weights of the simple directed cycle \(a\to c\to b\to d\to a\). No proper nonempty subset of the edges of a simple cycle has zero total torus weight: balance at each vertex forces inclusion of the next edge until the whole cycle is included. Independence of the clusters factors the cross expectation by cluster, and torus invariance makes every factor of nonzero weight vanish. A nonzero cross term therefore requires all four edges to lie in a single cluster, which is impossible if one of the paths is clean.

Consequently the squared off-diagonal output, after expectation, is the sum of the individual clean-path expectations plus the expectation of the squared sum of all dirty paths. The latter is nonnegative and may be dropped. This argument does not assume that different dirty paths are orthogonal and uses no Wick theorem.

The complete diagonal-output contribution to (13) is nonnegative and may be dropped. This is necessary for the present generality: an individual backtracking path can have nonzero mean when \(C\) is not real, and no Gaussian fourth-moment identity is available for it.

Using (10) in every clean path, the factor in (13) is

\[
\frac N2\frac{56}{(8N)^2}=\frac7{16N}.
\tag{16}
\]

For any cutoff \(L>0\), define

\[
r_{ab}=r_{ba}=\min\{t_{ab}^{-1},L\},\qquad r_{aa}=0,
\qquad s_a=\sum_{b\ne a}r_{ab},\qquad
A_L=\frac1{N^2}\sum_{a<b}r_{ab}.
\tag{17}
\]

For each color \(c\), let \(d_{\mathcal C}(c)\) be its degree in the edge cluster \(\mathcal C\), and define the number of ordered dirty paths by

\[
W_N=\sum_{\mathcal C\in\mathscr C}\sum_{c=1}^N
d_{\mathcal C}(c)\bigl(d_{\mathcal C}(c)-1\bigr).
\]

Every clean-path coefficient is positive, so reducing the reciprocals to (17) preserves its lower bound. The omitted dirty paths have total truncated weight at most \(L^2W_N\). Summing the ordered paths therefore gives

\[
\begin{aligned}
W_b
&\ge\frac7{16N}
\left[\sum_as_a^2-\sum_a\sum_{b\ne a}r_{ab}^2-L^2W_N\right]\\
&\ge N^2\left[\frac74A_L^2-\frac{7L}{8N}A_L
-\frac{7L^2W_N}{16N^3}\right].
\end{aligned}
\tag{18}
\]

The last step uses \(\sum_as_a=2N^2A_L\), Cauchy–Schwarz, and \(\sum_{a,b}r_{ab}^2\le L\sum_{a,b}r_{ab}=2LN^2A_L\). Equation (18) is valid even if its last expression is negative; the exact quantity \(W_b\) remains nonnegative.

The cutoff matters when one or a few roots have very small kinetic energy. It limits the missing backtracking term while retaining all entropy-producing roots. The fermion entropy of an individual root is bounded, which will supply exactly the same cutoff scale in the heat estimate.

The covariance and quartic path argument also works on the normal fiber of an arbitrary regular commuting nine-matrix background. In that case (10) reads \(C_{ab}\ge P_{ab}/(8Nt_{ab})\), where \(P_{ab}\) projects onto the eight-dimensional transverse hyperplane, and the path coefficient is at least \(\operatorname{Tr}P\operatorname{Tr}Q-\operatorname{Tr}(PQ)\ge56\). This does not establish a complete energy comparison on that general fiber: a torus-invariant cluster can have nonzero triangle moments, so its cubic background interaction cannot automatically be discarded. The actual theorem below uses the exact single-\(X_1\) coordinates, where there is no such cubic background term.

For later use, put \(D_N=\max_{\mathcal C,c}d_{\mathcal C}(c)\). Since the partition uses every root exactly once,

\[
\sum_{\mathcal C,c}d_{\mathcal C}(c)=N(N-1),\qquad
W_N\le(D_N-1)N(N-1).
\]

Thus \(D_N=o(N)\) is sufficient for \(W_N=o(N^3)\). A maximum cluster size of \(o(N)\), with size measured in root edges, is another sufficient condition, but is stronger than necessary. Matching-shaped clusters have degree at most one and contribute no dirty paths even when their number of correlated roots is of order \(N\).

## Positive physical comparison

Set

\[
K_t(\lambda)=\sum_{a<b}t_{ab}(\lambda)\widehat n^F_{ab},
\qquad
L_m=-\frac1{2N}\Delta_\lambda+\frac{Nm^2}{2}|\lambda|^2.
\tag{19}
\]

The root number operators are fixed in the ordered diagonal frame and preserve \(\mathcal F_N^T\). The slow operator has its Dirichlet realization on \(\mathcal W_N\).

Reality and normalization of the common field imply \(\langle b_\lambda,\partial b_\lambda\rangle=0\). The exact Vandermonde-flattened radial kinetic energy therefore retains \(|\partial f|^2/(2N)\); its additional bosonic derivative metric is nonnegative. All gauge-orbit kinetic squares are also nonnegative. This is precisely the slow kinetic argument already reviewed for Gaussian fields, and it uses only a real normalized field, not Gaussianity.

The transverse Yukawa expectation vanishes by centering and independence from the fermion value \(f(\lambda)\). The independent centered Cartan factor adds only nonnegative quartic variance: condition on \(Z\) in \([C_I+Z_I,C_J+Z_J]\), and the term linear in \(C\) has zero mean. Cartan kinetic and all unused scalar regulator terms are nonnegative. Together with (12), this proves on the core and its closure

\[
\boxed{
H_b\ge\mathcal K_{b,m}
:=L_m\otimes1+\frac1{16}K_t(\lambda)+W_b(\lambda)\,1
\ge L_m\otimes1.}
\tag{20}
\]

The exact nonnegative quartic expectation is retained in this comparison operator. The reciprocal cutoff in (18) will be used only to estimate its pointwise trace. Thus the comparison itself has no temperature-dependent negative remainder.

## Fiber trace

For \(x>0\),

\[
\log(1+e^{-x})\le\min\{\log2,(ex)^{-1}\}.
\tag{21}
\]

At inverse temperature \(\beta>0\), choose

\[
L=\frac{e\beta\log2}{16}.
\tag{22}
\]

With this choice, each root satisfies

\[
\log(1+e^{-\beta t_{ab}/16})
\le\frac{16}{e\beta}\min\{t_{ab}^{-1},L\}.
\tag{23}
\]

Let \(V=K_t/16+W_b\). Enlarge only the comparison fiber trace from \(\mathcal F_N^T\) to the complete fermion space. Using the sixteen root modes and \(256^{N-1}\) Cartan multiplicity, (18) and (23) give

\[
\begin{aligned}
\log\operatorname{tr}_{\mathcal F_N^T}e^{-\beta V(\lambda)}
\le{}&8(N-1)\log2\\
&+N^2\left[-\frac{7\beta}{4}A_L^2
+\left(\frac{256}{e\beta}+\frac{7\beta L}{8N}\right)A_L\right]
+\frac{7\beta L^2W_N}{16N}.
\end{aligned}
\tag{24}
\]

The physical state is not enlarged or projected. The root number operators preserve its torus-neutral fermion space; the full Fock trace is used solely as an upper bound.

The scalar quadratic in (24) has maximum

\[
\begin{aligned}
\frac{N^2}{7\beta}
\left(\frac{256}{e\beta}+\frac{7\beta L}{8N}\right)^2
={}&\frac{65536N^2}{7e^2\beta^3}
+4N\log2\\
&+\frac{7e^2\beta^3(\log2)^2}{16384}.
\end{aligned}
\tag{25}
\]

The extra dirty-path term in (24), after substituting (22), is \(7e^2\beta^3(\log2)^2W_N/(4096N)\). The bounds are uniform in all cluster wavefunctions, kinetic expectations, and slow eigenvalues. Set

\[
C_P=\frac{65536}{7e^2},\qquad
C_R=\frac{7e^2(\log2)^2}{16384}.
\tag{26}
\]

Then

\[
\operatorname{tr}_{\mathcal F_N^T}e^{-\beta V(\lambda)}
\le\exp\!\left[
\frac{C_PN^2}{\beta^3}
+\bigl(8(N-1)+4N\bigr)\log2
+C_R\beta^3\left(1+\frac{4W_N}{N}\right)\right].
\tag{27}
\]

## Complete trace and entropy

The finite-fiber heat argument in the [slow Gaussian proof](slow-gaussian-entropy.md#complete-comparison-trace) applies to (20) without change. The number operators have a fixed common occupation basis, and the exact scalar potential \(W_b\) is nonnegative. Scalar Feynman–Kac followed by closed-path convexity, or form Golden–Thompson, bounds the complete comparison trace by the supremum in (27) times the scalar Dirichlet oscillator trace. Enlarging the latter to the full trace-free hyperplane gives

\[
\boxed{\begin{aligned}
\operatorname{Tr}e^{-\beta H_b}
\le{}&[2\sinh(\beta m/2)]^{-(N-1)}\\
&\times\exp\!\left[
\frac{C_PN^2}{\beta^3}
+\bigl(8(N-1)+4N\bigr)\log2
+C_R\beta^3\left(1+\frac{4W_N}{N}\right)\right].
\end{aligned}}
\tag{28}
\]

The operator being traced is the actual trial compression, not the unrestricted Hamiltonian. The scalar oscillator and finite fermion fiber establish compactness; the form ordering in (20) then gives the first heat-trace comparison by min–max. Local Schwartz regularity gives locally bounded coefficients. Standard positive-potential exhaustion extends the scalar heat proof to the full open chamber.

For any density matrix in the stated form closure with finite physical mean energy density

\[
u=\frac1{N^2}\operatorname{Tr}(\rho H_b)
=\frac1{N^2}\operatorname{Tr}(\widehat\rho H_{N,m}),
\tag{29}
\]

the Gibbs entropy inequality yields, for every \(\beta>0\),

\[
\boxed{\begin{aligned}
\frac{S(\widehat\rho)}{N^2}
\le{}&\beta u+\frac{C_P}{\beta^3}
+C_R\beta^3\left(\frac1{N^2}+\frac{4W_N}{N^3}\right)\\
&+\frac{\bigl(8(N-1)+4N\bigr)\log2
-(N-1)\log(2\sinh(\beta m/2))}{N^2}.
\end{aligned}}
\tag{30}
\]

Finite energy implies finite entropy by this comparison, including for infinite-rank density matrices. The argument uses the full density matrix on the slow–fermion Hilbert space, not a classical distribution of positions or a pointwise entropy. No common slow envelope or fixed conditional fermion spectrum is assumed.

At fixed \(u>0\), minimize the leading terms by choosing \(\beta_u=(3C_P/u)^{1/4}\). Their value is

\[
\boxed{
C_Su^{3/4},\qquad
C_S=\frac{4C_P^{1/4}}{3^{3/4}}
=\frac{64}{3^{3/4}7^{1/4}\sqrt e}.}
\tag{31}
\]

This constant is four times that in the slow Gaussian theorem. Its larger value is the cost of using only kinetic uncertainty and second moments. It controls the planar entropy when \(W_N=o(N^3)\); the finite-rank loss is displayed explicitly in (30).

The slow marginal also obeys the unchanged oscillator estimate, because (20) retains \(L_m\) as a positive summand:

\[
S(\rho_s)
\le(N-1)\left[1+\log\frac{N^2u}{(N-1)m}\right]
=O_{m,u}(N\log N).
\tag{32}
\]

## Ordered consequence

Fix a prescribed nonnegative budget \(w_N\). Let \(\mathfrak S_{N,m}^{\rm cluster}(u;w_N)\) be the supremum of \(S(\widehat\rho)/N^2\) over all root partitions with \(W_N\le w_N\), all common fields satisfying (3)–(4), and all densities in their specified form closures with physical mean energy at most \(N^2u\). Define the supremum of an empty class as \(-\infty\). Equation (30) is uniform over this entire class after replacing \(W_N\) by \(w_N\). The prescribed budget is necessary when taking a per-rank supremum; one cannot impose only an unspecified eventual condition on whichever partition maximizes at that rank.

If \(w_N/N^3\to0\), for each fixed \(u,m>0\) use the rank-independent \(\beta_u\) in (30) and then take rank first. The oscillator term is \(O_{m,u}(N^{-1})\), the scalar-square correction is \(O_u(N^{-2})\), and the dirty-path correction tends to zero by the budget assumption. Hence

\[
\boxed{
\limsup_{m\downarrow0}\limsup_{N\to\infty}
\mathfrak S_{N,m}^{\rm cluster}(u;w_N)
\le C_Su^{3/4}.}
\tag{33}
\]

The slow marginal entropy density vanishes in the same order. Equivalently, (33) applies sequencewise to any family whose chosen partitions satisfy \(W_N=o(N^3)\) at each fixed positive mass; this sequencewise version does not require a mass-uniform budget. There is no claim when mass and rank vary simultaneously: the oscillator correction contains \(\log(1/m)/N\). No full-sequence thermal limit or optimizer is assumed.

More generally, a prescribed budget with \(\limsup_Nw_N/N^3\le w<\infty\) gives the quantitative bound

\[
\boxed{
\limsup_{m\downarrow0}\limsup_{N\to\infty}
\mathfrak S_{N,m}^{\rm cluster}(u;w_N)
\le C_Su^{3/4}+8\log2\,\sqrt w.}
\tag{34}
\]

Indeed, (30) bounds the left side by \(\inf_{\beta>0}[\beta u+C_P\beta^{-3}+4C_Rw\beta^3]\). At its minimizer, \(C_P\beta^{-3}=u\beta/3+4C_Rw\beta^3\), so \(\beta\le(3C_P/u)^{1/4}\) and \(4C_Rw\beta^6\le C_P\). The minimum is therefore at most \(C_Su^{3/4}+2\sqrt{4C_PC_Rw}\), which is (34) because \(4C_PC_R=16(\log2)^2\). The case \(w=0\) is (33). Within this same shared pure-field class, an entropy density \(s>C_Su^{3/4}\) consequently requires \(w\ge[(s-C_Su^{3/4})/(8\log2)]^2\). This quantifies the necessary correlated-path density; it does not account for entropy from mixed cluster bosons or additional transverse labels.

The independent-root case has \(W_N=0\), so it is covered without an asymptotic cluster condition. The Gaussian block trial belongs to that case through the form-closure inclusion already established in the [adaptive note](adaptive-gaussian-entropy.md#gaussian-block-inclusion). Its \(u^{3/4}\) lower exponent therefore cannot be improved within the present class by replacing Gaussian root profiles with arbitrary non-Gaussian profiles, or by adding correlations in root clusters with \(W_N=o(N^3)\). The [momentum-correlated block family](correlated-block-entropy.md) remains outside the class because its fermion state depends on bosonic variables.

The remaining restrictions are substantive: the same pure cluster-product field must be shared by the whole density matrix; different clusters are independent; cluster wavefunctions are real and torus invariant; and fermion factors cannot depend on transverse bosons. The dirty-path budget controls the allowed size of correlations around each color, rather than merely counting correlated roots. Mixed cluster states or additional transverse labels carry entropy absent from (6) and require a different argument. Equation (33) is therefore an obstruction to a concrete variational mechanism, not an upper bound on the unrestricted BFSS entropy.
