# Cutoff rank comparison

This note advances the rank comparison isolated by the [uniform Galerkin theorem](planar-variational-route.md). It proves a full-sequence limit for the exact singlet reference entropy, and then a full-sequence **BFSS pressure limit in small bosonic occupation windows**, retaining every fermion state. Those small windows provably miss the full pressure by a positive amount. Explicit Gram and restriction estimates explain why extending fixed-degree invariant theory to the required occupation window is a substantive additional step.

The entry, full problem, and current status were read. All pressures below use the prescribed Hamiltonian and ordinary singlet trace without an energy subtraction. The rank limit for the required window \(Q_N\le KN^2\), with fixed \(K>0\), remains unproved.

The reference limit, small-window Hamiltonian estimate, and Gram/restriction bounds passed an [independent review](cutoff-rank-review.md), including separate audits of the reference entropy and restriction normalization.

## Exact result

Let \(d=N^2-1\), \(Q_N=T+Nr^2/2-9d/2\), and

\[
M_N=\dim\left[\Lambda^*(\mathbb C^8\otimes\mathfrak{sl}_N\mathbb C)\right]^{SU(N)}.
\]

The following finite limit exists:

\[
s_F:=\lim_{N\to\infty}\frac{\log M_N}{N^2},
\qquad
C_9\le s_F\le8\log2-1,
\qquad
C_9:=\frac{13149642707}{3273098400}
=4.0174907992378\ldots.
\tag{1}
\]

For an integer \(L\ge0\), let \(P_L=\mathbf1_{[0,L]}(Q_N)\) on the full singlet space, and set

\[
p_{N,m}^{[L]}(\beta)
=\frac1{N^2}\log\operatorname{Tr}_{\operatorname{Ran}P_L}
e^{-\beta(P_LH_{N,m}P_L)|_{\operatorname{Ran}P_L}}.
\]

**Small-window theorem.** For every sequence \(L_N=o(\sqrt N)\), every fixed \(m>0\), and every \(\beta>0\),

\[
\lim_{N\to\infty}p_{N,m}^{[L_N]}(\beta)
=s_F-\beta\,\frac{45+9m^2}{4}.
\tag{2}
\]

Convergence is locally uniform in positive \(\beta\). In contrast, the full pressure obeys

\[
\liminf_{N\to\infty}
\left[p_{N,m}(\beta)-p_{N,m}^{[L_N]}(\beta)\right]
\ge\beta\left(\frac92+\frac{9m^2}{8}\right)>0.
\tag{3}
\]

Thus increasing a fixed-degree bosonic basis, or even allowing the stated slowly growing degrees, cannot approximate the required pressure after taking the rank limit. Equation (3) is a comparison between actual singlet compressions and the actual full trace, rather than an assertion that the full rank limit fails to exist.

## Reference entropy

The exact positive character formula proved in [gibbs-trial.md](gibbs-trial.md#exact-projection) is

\[
\mathcal D_N(q)
=\operatorname{Tr}_{\mathrm{singlet}}q^{Q_N}
=\int_{U(N)}
\frac{\det(1+\operatorname{Ad}U)^8}
{\det(1-q\operatorname{Ad}U)^9}\,dU,
\qquad 0\le q<1.
\tag{4}
\]

The adjoint representation in (4) is traceless. At \(q=0\), the trace selects the bosonic vacuum and \(\mathcal D_N(0)=M_N\). The \(U(N)\) integral equals the \(SU(N)\) integral because its integrand is invariant under scalar multiplication of \(U\).

Let \(\lambda\) denote probability Lebesgue measure on the circle. Define

\[
K_q(\delta)
=\log|1-e^{i\delta}|
+8\log|1+e^{i\delta}|
-9\log|1-qe^{i\delta}|,
\]

\[
\mathcal E_q(\mu)
=\iint K_q(\theta-\phi)\,d\mu(\theta)d\mu(\phi).
\]

The two negative logarithmic singularities are assigned value \(-\infty\); the final term is continuous and bounded for fixed \(q<1\). Weyl integration gives

\[
\mathcal D_N(q)
=\frac{2^{8(N-1)}}{N!(1-q)^{9(N-1)}}
\int_{\mathbb T^N}
\exp\left[\sum_{i\ne j}K_q(\theta_i-\theta_j)\right]
\,d\lambda^{\otimes N}.
\tag{5}
\]

**Reference limit.** For every fixed \(0\le q<1\),

\[
\lim_{N\to\infty}N^{-2}\log\mathcal D_N(q)
=\max_{\mu\in\mathcal P(\mathbb T)}\mathcal E_q(\mu).
\tag{6}
\]

This is a genuine full-sequence limit; neither side is defined using an unproved equality of rank upper and lower envelopes.

### Upper bound

For sufficiently large \(A\), \(K_{q,A}=\max(K_q,-A)\) is a continuous bounded kernel and \(K_{q,A}(0)=-A\). If \(\mu_N=N^{-1}\sum_i\delta_{\theta_i}\), then

\[
\sum_{i\ne j}K_q(\theta_i-\theta_j)
\le N^2\mathcal E_{q,A}(\mu_N)+NA.
\]

The prefactor in (5) has logarithm \(o(N^2)\). Thus

\[
\limsup_NN^{-2}\log\mathcal D_N(q)
\le\inf_A\max_\mu\mathcal E_{q,A}(\mu)
=\max_\mu\mathcal E_q(\mu).
\tag{7}
\]

For the equality, choose maximizers for increasing \(A\), extract a weakly convergent subsequence on the compact probability-measure space, and compare its values with every fixed truncation. Passing that fixed truncation to infinity proves the required inequality. The reverse inequality is immediate. This uses compactness and monotone continuous truncations, not a minimax assertion without hypotheses.

### Lower bound

For a smooth strictly positive density \(\rho\) relative to \(\lambda\), Jensen's inequality in (5) gives

\[
\log\mathcal D_N(q)
\ge\log C_{N,q}
+N(N-1)\mathcal E_q(\rho\lambda)
-N\int\rho\log\rho\,d\lambda.
\tag{8}
\]

Every finite-energy probability measure can be approximated in energy by such densities. To verify this with both singularities present, convolve \(\mu\) with the Poisson kernel \(P_r\), \(0<r<1\). Smoothing both variables gives

\[
\iint\log|1\pm e^{i(\theta-\phi)}|\,d(P_r*\mu)(\theta)d(P_r*\mu)(\phi)
=\iint\log|1\pm r^2e^{i(\theta-\phi)}|\,d\mu(\theta)d\mu(\phi).
\]

The identity

\[
|1\pm a e^{i\delta}|^2
=a|1\pm e^{i\delta}|^2+(1-a)^2
\]

controls the negative parts uniformly for \(a\) bounded away from zero. Finite \(\mathcal E_q(\mu)\) forces both singular negative parts to be separately integrable, because all other contributions are bounded above. Dominated convergence therefore applies as \(r\uparrow1\); the \(q\)-dependent term converges by continuity. Equations (7) and (8) prove (6). Uniform circle measure has energy zero, while the kernel is bounded above, so the maximum is finite.

At \(q=0\), (6) proves existence of \(s_F\). The lower bound \(s_F\ge7/4\) follows by inserting the density \(1+\cos\theta\), as in the previous finite-rank singlet-count estimate.

### Explicit entropy witness

A higher-degree positive density improves that lower bound. For every integer \(p\ge1\), set

\[
\rho_p(\theta)=\frac{|1+e^{i\theta}|^{2p}}{\binom{2p}{p}},
\qquad
\widehat\rho_p(k)=\frac{\binom{2p}{p-k}}{\binom{2p}{p}}
\quad(0\le k\le p),
\qquad \widehat\rho_p(k)=0\quad(k>p).
\tag{8a}
\]

The binomial identity for \((1+z)^p(1+z^{-1})^p\) proves these coefficients and \(\int\rho_p\,d\lambda=1\). The density is smooth and nonnegative and has finite logarithmic energy. Its zero at the antipodal point is allowed in (6), or can be handled by the Poisson approximation above. The Fourier coefficients of \(K_0\) are \(7/k\) for odd cosine modes and \(-9/k\) for even cosine modes. Abel smoothing of the logarithmic kernels, followed by their finite pairing with (8a), therefore gives

\[
s_F\ge\mathcal E_0(\rho_p\lambda)
=\sum_{k=1}^p\frac{8(-1)^{k+1}-1}{k}
\left[\frac{\binom{2p}{p-k}}{\binom{2p}{p}}\right]^2.
\tag{8b}
\]

At \(p=2\), this is \(215/72\). The choice \(p=9\) yields exactly \(C_9\) in (1). This is a specific explicit witness, not a claim that it maximizes the circle variational problem. Its rational value was checked independently with exact arithmetic. Since the [multi-block isometry](multi-block-entropy.md#exact-fermion-entropy-corollary) retains every fermion-singlet label, \(s_F\), and hence the explicit \(C_9\), can replace \(7/4\) in the corresponding block entropy bounds.

### Projection cost

There is also a useful uniform upper bound. Put \(X=|\operatorname{Tr}U|^2\le N^2\), and normalize the fermionic character by its full dimension. Its root factors give

\[
\frac{\det(1+\operatorname{Ad}U)^8}{2^{8d}}
=\prod_{i<j}\left|\cos\frac{\theta_i-\theta_j}{2}\right|^{16}
\le e^{-2(N^2-X)}.
\tag{9}
\]

The normalized bosonic character in (4) is at most one. Haar moments satisfy

\[
\mathbb E X^j
=\sum_{\substack{\nu\vdash j\\\ell(\nu)\le N}}(f^\nu)^2
\le j!,
\]

by Schur–Weyl decomposition and the regular representation of the symmetric group. Hence \(\mathbb E e^{aX}\le(1-a)^{-1}\) for \(0\le a<1\). Since \(X\le N^2\),

\[
\mathbb E e^{-2(N^2-X)}
\le e^{-aN^2}\mathbb E e^{aX}
\le eN^2e^{-N^2},
\qquad a=1-N^{-2}.
\]

It follows that

\[
\mathcal D_N(q)
\le eN^2e^{-N^2}\,2^{8d}(1-q)^{-9d}.
\tag{10}
\]

In particular, \(s_F\le8\log2-1\), completing (1).

Let \(\mathcal C_N(L)\) denote the dimension of the exact full-singlet space with \(Q_N\le L\). Using \(\mathcal C_N(L)\le q^{-L}\mathcal D_N(q)\) and optimizing \(q=L/(L+9d)\) yields

\[
\mathcal C_N(L)
\le eN^2e^{-N^2}\,2^{8d}
\frac{(L+9d)^{L+9d}}{L^L(9d)^{9d}},
\tag{11}
\]

with the usual \(0^0=1\) convention. Thus the ambient-dimension entropy estimate at \(L=KN^2\) improves by at least one in its \(N^{-2}\log\) exponent. This is an upper bound, not a full-sequence limit for that extensive cutoff.

### Subquadratic occupation

The nonnegative fermion character gives a sharper comparison when \(L=o(N^2)\). If \(\chi_{\mathcal B_{\le L}}\) is the character of the finite bosonic occupation window, then

\[
M_N
\le\mathcal C_N(L)
=\int\chi_{\mathcal B_{\le L}}(U)\chi_{\mathcal F}(U)\,dU
\le M_N\binom{9d+L}{L}.
\tag{12}
\]

The lower bound uses the bosonic vacuum. For the upper bound, use \(\chi_{\mathcal F}(U)\ge0\) and \(|\chi_{\mathcal B_{\le L}}(U)|\le\dim\mathcal B_{\le L}\). Since the binomial logarithm is \(o(N^2)\) for \(L_N=o(N^2)\), (12) proves

\[
\lim_{N\to\infty}N^{-2}\log\mathcal C_N(L_N)=s_F.
\tag{13}
\]

Keeping all fermions is important: truncating the **total** boson-plus-fermion creation degree at \(o(N^2)\) has only subexponential ambient dimension and loses this entropy.

## Hamiltonian comparison

Let \(a_A,a_A^\dagger\) be the mass-\(N\), frequency-one oscillator operators, with \(A=(I,a)\), and write \(z_A=a_A+a_A^\dagger\), so \(x_A=z_A/\sqrt{2N}\). Define \(B^\dagger=\sum_A(a_A^\dagger)^2\). Normal ordering the exact BFSS Hamiltonian gives

\[
H_{N,m}-d c_m
=\frac{9+m^2}{2}Q_N
+\frac{7+m^2}{4}(B+B^\dagger)
+V_{4,\mathrm{normal}}+F,
\qquad c_m=\frac{45+9m^2}{4}.
\tag{14}
\]

Here

\[
V=9d+2\sum_A:z_A^2:+V_{4,\mathrm{normal}}.
\tag{15}
\]

To check (15), each ordered \(I\ne J\) quartic has coefficient \(1/(16N)\). Its two nonzero single contractions use \(\sum_{a,c}f^{abc}f^{ab'c}=2N\delta_{bb'}\), and its double contraction uses \(2Nd\). Summing the \(72\) ordered pairs gives the scalar \(9d\) and quadratic coefficient \(2\). Combining this with

\[
T+M=\frac{9d(1+m^2)}4
+\frac{1+m^2}{2}Q_N
+\frac{m^2-1}{4}(B+B^\dagger)
\]

proves (14).

For a coefficient tensor \(T\) and a normally ordered monomial with \(r\) creation and \(s\) annihilation operators, \(r+s=4\), symmetric Fock-space contraction gives

\[
\|A_{r,s}(T)P_L\|\le\|T\|_{\mathrm{HS}}(L+4)^2.
\tag{16}
\]

One first applies the \(s\)-fold annihilation map, whose norm on occupation \(n\) is \(\sqrt{n!/(n-s)!}\), then the tensor map of norm at most \(\|T\|_{\mathrm{HS}}\), and finally the \(r\)-fold creation map. No factor depending on the number of oscillator modes enters this estimate.

The color tensor \(T_{abde}=\sum_c f^{abc}f^{dec}\) has

\[
\|T\|_{\mathrm{HS}}^2=(2N)^2d.
\]

After the coefficient \(1/(16N)\), each ordered-species tensor has norm \(\sqrt d/8\). There are \(72\) ordered species pairs and at most \(16\) creation/annihilation assignments. Thus

\[
\|V_{4,\mathrm{normal}}P_L\|
\le144\sqrt d\,(L+4)^2.
\tag{17}
\]

The pair tensor in \(B^\dagger\) has norm \(3\sqrt d\), so its cutoff norm is \(O(N(L+2))\). Finally, write \(F=\sum_Ax_AB_A\). The established fermion estimate \(\sum_AB_A^2\le240Nd\), proved in [gram-entropy.md](gram-entropy.md), and the creation/annihilation bounds give

\[
\|FP_L\|
\le\sqrt{120d}\left(\sqrt L+\sqrt{L+1}\right).
\tag{18}
\]

All these estimates hold before singlet restriction and retain the entire fermion space. Together they prove

\[
\left\|P_LH_{N,m}P_L-dc_mP_L\right\|
\le C_mN(L+4)^2.
\tag{19}
\]

Therefore

\[
\left|
p_{N,m}^{[L]}(\beta)-\frac{\log\mathcal C_N(L)}{N^2}
+\beta c_m\frac d{N^2}
\right|
\le C_m\beta\,\frac{(L+4)^2}{N}.
\tag{20}
\]

Equation (13) and \(L_N=o(\sqrt N)\) prove (2). The normal-ordering identity, tensor norm, and dimension-independent Fock estimate were checked independently.

For (3), the already proved Gaussian-frequency-two singlet subspace has dimension \(M_N\) and scalar compression

\[
d\left(\frac{27}{4}+\frac{9m^2}{8}\right).
\]

The Gibbs variational principle therefore gives

\[
p_{N,m}(\beta)
\ge N^{-2}\log M_N
-\beta\frac d{N^2}\left(\frac{27}{4}+\frac{9m^2}{8}\right).
\]

Subtracting (2) gives the claimed positive gap. No assumption that the full pressure converges is involved.

## Trace Gram comparison

Even products of a single short invariant trace exhibit an extensive obstruction to a naive planar Gram approximation. Use one adjoint bosonic species and set

\[
S^\dagger=\sum_{a=1}^d(a_a^\dagger)^2,\qquad
c^\dagger=\frac{S^\dagger}{\sqrt{2d}}.
\]

The states \((c^\dagger)^k|0\rangle\) are exact singlets of occupation \(2k\). Since

\[
[S,S^\dagger]=4Q+2d,
\]

induction gives

\[
\|(c^\dagger)^k|0\rangle\|^2
=k!\prod_{j=0}^{k-1}\left(1+\frac{2j}{d}\right).
\tag{21}
\]

For fixed \(k\), the planar answer is \(k!\). For \(k=\lfloor\kappa d\rfloor\), however,

\[
\lim_{N\to\infty}\frac1{N^2}
\log\frac{\|(c^\dagger)^k|0\rangle\|^2}{k!}
=\frac{(1+2\kappa)\log(1+2\kappa)-2\kappa}{2}>0.
\tag{22}
\]

For every fixed \(K>0\), choose \(0<2\kappa<K\); these states lie inside the required window \(Q_N\le KN^2\). Thus the natural fixed-degree planar trace map has no \(e^{o(N^2)}\) upper Gram comparison uniformly over that window. In this example convergence of the relative norm to one already requires \(k=o(N)\).

This is not a state-counting deficit or a pressure nonconvergence theorem. Orthonormalization can remove this particular norm distortion, but must then be included in the Hamiltonian comparison. Similarly, Cayley–Hamilton gives exact kernels in an unquotiented universal trace-word presentation already at degree \(N+1\); a high-occupation comparison must use the exact rank-dependent quotient.

## Restriction condition number

There is a stronger obstruction to using algebraic restriction as a rank identification. It already occurs in one bosonic creation matrix with the fermion vacuum. Let \(R_{N,n}\), \(n<N\), evaluate an invariant polynomial on a traceless upper-left \(n\times n\) block and set all other entries to zero. Use physical Bargmann Gaussian norms with covariance \(1/M\) at rank \(M\), so a degree-\(k\) polynomial has norm squared scaled by \(M^{-k}\) relative to canonical creation coordinates. The result below includes this rank-dependent physical scaling.

On full, not yet traceless, matrices the Schur polynomial norms are

\[
\|s_\nu\|_M^2=M^{-k}f_\nu(M),\qquad
f_\nu(M)=\prod_{(i,j)\in\nu}(M+j-i),\qquad |\nu|=k.
\tag{23}
\]

Schur orthogonality and this product are the Gaussian identities in [Corley–Jevicki–Ramgoolam, equation (3.1) and equations (4.4)–(4.5)](https://arxiv.org/abs/hep-th/0111222), with the Gaussian rescaling written explicitly. Restriction takes \(s_\nu\) to the same Schur polynomial at rank \(n\), or zero when it has too many rows. Thus its nonzero singular values are

\[
\sigma_\nu^2
=\left(\frac Nn\right)^k\frac{f_\nu(n)}{f_\nu(N)}
=\prod_{(i,j)\in\nu}
\frac{1+(j-i)/n}{1+(j-i)/N}.
\tag{24}
\]

### Small singular direction

Let \(h=\lfloor n/2\rfloor\), choose an even integer \(0<r<h\), and form the symmetric polynomial

\[
P_{n,r}(z_1,\ldots,z_n)
=\sum_{\mathcal M}
\prod_{(i,j)\in\mathcal M}(z_i-z_j)^r,
\tag{25}
\]

where \(\mathcal M\) ranges over matchings of \(h\) disjoint pairs, leaving one index unused when \(n\) is odd. It is homogeneous of degree \(k=rh\), translation invariant, and has individual-variable degree at most \(r\). It is nonzero on traceless matrices: choose distinct real eigenvalues and subtract their mean; every summand is nonnegative and some are positive.

Schur–monomial triangularity implies that its Schur expansion has only partitions with \(\nu_1\le r\). For every such partition of \(k=rh\),

\[
\frac1k\sum_{(i,j)\in\nu}(j-i)
\le\frac{r-h}{2}=:\mu<0.
\tag{26}
\]

Indeed, \(\sum_i\nu_i^2\le rk\), while filling the first \(h\) rows to their maximal length \(r\) minimizes \(\sum_i i\nu_i\), giving \(\sum_i i\nu_i\ge rh(h+1)/2\). Apply this to
\(\sum(j-i)=\frac12\sum_i\nu_i^2+\frac12k-\sum_i i\nu_i\).

The function

\[
\phi(c)=\log(1+c/n)-\log(1+c/N),\qquad c>-n,
\]

is increasing and concave. Equations (24)–(26) and Jensen's inequality therefore give

\[
\sigma_\nu^2\le e^{k\phi(\mu)}<1
\tag{27}
\]

throughout the Schur support of (25).

Removing the scalar matrix coordinate preserves the estimate. Evaluation of the normalized trace coordinate at zero is a coisometry \(A_M\) on Bargmann space; its adjoint embeds a traceless polynomial as a polynomial independent of that coordinate. Full-matrix restriction \(R_U\) and traceless restriction \(R_{\mathrm{sl}}\) obey

\[
A_nR_U=R_{\mathrm{sl}}A_N.
\]

Since (25) is translation invariant, its trace-vacuum embedding is the same polynomial. Taking adjoints and applying (27) yields

\[
\|R_{\mathrm{sl}}^*P_{n,r}\|
\le e^{k\phi(\mu)/2}\|P_{n,r}\|.
\]

Consequently **every** invariant lift obeys

\[
R_{\mathrm{sl}}F=P_{n,r}
\quad\Longrightarrow\quad
\frac{\|F\|}{\|P_{n,r}\|}
\ge e^{-k\phi(\mu)/2}.
\tag{28}
\]

This follows from
\(\|P_{n,r}\|^2=\langle F,R_{\mathrm{sl}}^*P_{n,r}\rangle\);
it is a minimum-over-all-lifts estimate, not the norm of a poorly chosen lift.

For \(n/N\to f\in(0,1)\), \(r/N\to\rho\in(0,f/2)\), the logarithm in (28), divided by \(N^2\), tends to

\[
B_{f,\rho}
=\frac{\rho f}{4}
\log\frac{1-f/4+\rho/2}{3/4+\rho/(2f)}
>0.
\tag{29}
\]

Choosing \(0<\rho<\min(f/2,2Kf)\) puts the witness inside both cutoffs \(Q_N\le KN^2\), \(Q_n\le Kn^2\). Thus changing from canonical to physical Gaussian normalization does not remove this obstruction.

### Large singular direction

At the same even degree \(k=2l\), the traceless radial invariant has the exact norm

\[
\|(\operatorname{Tr}Z^2)^l\|_M^2
=M^{-2l}4^l l!(d_M/2)_l,\qquad d_M=M^2-1.
\tag{30}
\]

Restriction maps this polynomial to the same radial invariant. Its norm ratio is therefore an operator-norm lower bound for restriction. If \(l/N^2\to c>0\), this ratio has logarithmic limit

\[
A_f(c)
=\frac12\int_0^c
\log\frac{f^2+2x}{f^2(1+2x)}\,dx>0.
\tag{31}
\]

Combining the small singular direction with (31), the condition number, defined using the smallest nonzero singular value of the surjective homogeneous restriction, satisfies

\[
\kappa\!\left(R_{N,n}\big|_{\deg k}\right)
\ge\exp\left[
\left(A_f(\rho f/4)+B_{f,\rho}-o(1)\right)N^2
\right].
\tag{32}
\]

Multiplying the whole degree-\(k\) map by any scalar leaves this condition number unchanged. The invariant-theory restriction is indeed surjective, since traces generate invariant polynomials; surjectivity alone therefore supplies no uniformly well-conditioned Hilbert-space comparison at these degrees. The one-species sector and the fermion vacuum are orthogonal multidegree sectors of the full creation space, so adding other species does not repair a uniform comparison restricted to these inputs.

Equation (32) does not turn automatically into a pressure error: these are exceptional directions, and no claim is made that they have appreciable Gibbs weight. A comparison controlling the Gram matrix only on thermally relevant states could still succeed. The result rules out the proposed uniform near-isometry or uniformly subexponential-cost lifting shortcut, not the planar limit.

The subsequent [interacting deletion theorem](interacting-rank-control.md#complete-witness-deletion) resolves the thermal weight of this specific witness sector. At each fixed \(\beta>0\) and sufficiently small fixed positive mass, the entire invariant one-matrix sector with a fixed fermion vacuum has Gibbs weight tending to zero and can be deleted with vanishing pressure-density cost. Within \(Q_N\le KN^2\), its dimension is only \(e^{O_K(N)}\); positivity and the actual positive pressure lower bound give exponentially small weight there. The uniform Galerkin theorem and the Gibbs occupation bound extend the conclusion to the full infinite-rank sector. This does not bound the dimension or thermal weight of all poorly conditioned directions.

## Remaining rank task

The positive reference ensemble (4), the subquadratic singlet entropy (13), and the small-window BFSS pressure (2) now have full-sequence limits. They do not establish the fixed-\(K\) rank envelopes required by the uniform Galerkin theorem. Equation (3) prevents replacing that task by a degree cutoff \(L_N=o(\sqrt N)\), and (22) prevents importing a fixed-degree planar Gram limit uniformly without a new estimate. No pressure-gap theorem for every subquadratic cutoff is claimed.

To complete the uniform Galerkin route, the rank comparison must cover bosonic occupation of order \(N^2\), exact singlet entropy, and the corresponding rank-dependent Gram matrix and Hamiltonian. The reference variational formula supplies an exact entropy benchmark, not an interacting quantum Gibbs variational formula. No equality of limsup and liminf has been assumed for the interacting extensive cutoff.
