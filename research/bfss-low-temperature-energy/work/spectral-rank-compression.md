# Spectral rank compression

This canonical note preserves the mathematics of the [frozen source](../msg/rank-pressure19.md); promotion changes its title, links, and provenance only.

Lacia read the full [entry](../ENTRY.md), [prescribed problem](../input/problem.md), [variational cutoff theorem](planar-variational-route.md), [block obstruction](planar-existence.md), [complete defect comparison](complete-defect-rank-comparison.md), and [continuation 18 handoff](continuation18-handoff.md). This branch seeks a rank comparison independent of the one-color response estimate. The new unconditional statement is an isometric compression of the entire interacting low-energy spectral subspace into a finite oscillator window, with a uniform energy shift. A subsequent conditional theorem gives an explicit rank and average-energy test on finite Gram matrices that would establish full-rank pressure convergence. No amplification satisfying that test has been constructed.

The complete twenty-equation derivation passes its [independent review](spectral-rank-compression-review.md), including a separate [localization and form-domain check](../msg/rank-pressure-localization-review19.md). The source author and root also read the full derivation. The reviewed claim is the spectral isometry and the conditional Gram criterion; the review does not establish its missing rank-amplification hypothesis.

The existing [spectral route](spectral-route.md) already proves exponential high-energy control, a cumulative-entropy Laplace principle, and the separate uniqueness condition needed for every-temperature energy convergence. Those are not claimed as new. The existing [singlet moment and entropy theorem](singlet-moment-entropy.md) excludes recovering ordinary entropy from fixed polynomial moments alone. The construction below keeps actual finite-dimensional subspaces and their dimensions instead.

## Spectral isometry

Fix a positive mass, write \(H=H_{N,m}\), and work throughout on the exact full-singlet Hilbert space, retaining all fermions. Let

\[
Q=\frac{P^2}{2N}+\frac N2 R^2-\frac{9(N^2-1)}2,
\qquad F_u=\mathbf1_{[0,uN^2]}(H),\qquad
P_K=\mathbf1_{[0,KN^2]}(Q).
\tag{1}
\]

Every projection in (1) is physical. In particular, \(F_u\) is the interacting spectral projection, rather than the oscillator projection. Put

\[
c_m=\min\{1,m^2/2\},\qquad
a_m(u)=\frac{u+32/m^2}{c_m}.
\tag{2}
\]

The form estimate in the variational theorem gives

\[
H\ge c_m\left(Q+\frac{9(N^2-1)}2\right)
-\frac{32(N^2-1)}{m^2},\qquad
F_uQF_u\le a_m(u)N^2F_u.
\tag{3}
\]

The second inequality is a quadratic-form bound on the whole spectral subspace, including all its superpositions. It is stronger than a Gibbs mean bound and follows directly from the spectral support of \(F_u\).

Choose the same Lipschitz cutoff as in the variational theorem: \(f=\cos\theta(Q/(KN^2))\), \(g=\sin\theta(Q/(KN^2))\), with \(\theta=0\) below one and \(\theta=\pi/2\) above two. Then \(f\) has range in \(P_{2K}\), and

\[
f^2+g^2=1,\qquad
g^2\le\frac{Q}{KN^2},\qquad
\mathcal R=fHf+gHg-H,\qquad
\|\mathcal R\|\le\frac{C_m}{N},\quad K\ge2.
\tag{4}
\]

The last bound is the operator estimate before taking its Gibbs expectation in the established localization proof. Its constant is independent of \(K,N\). For clarity, finite occupation bandwidth gives only nine nonzero occupation diagonals of \(\mathcal R\); their scalar coefficients are \(O((KN^2)^{-2})\), while the compression of \(H\) up to occupation \(2KN^2+4\) has norm \(O_m(K^2N^3)\). Their product is \(O_m(N^{-1})\). The two cutoffs commute with gauge action and fermion parity. No fermion path-integral sign is used.

Suppose \(K\ge2\) and \(K>a_m(u)\). On \(\operatorname{Ran}F_u\), set

\[
B=F_uf^2F_u,\qquad
J_{N,u,K}=fF_uB^{-1/2}.
\tag{5}
\]

The domain of \(B^{-1/2}\) here is the finite-dimensional range of \(F_u\); a zero-dimensional range is harmless. Equations (3)–(4) imply

\[
\left(1-\frac{a_m(u)}K\right)F_u\le B\le F_u,
\qquad J_{N,u,K}^*J_{N,u,K}=F_u,
\qquad\operatorname{Ran}J_{N,u,K}\subset\operatorname{Ran}P_{2K}.
\tag{6}
\]

Thus \(J\) is an actual isometry. Supersymmetric positivity on singlets, including the added positive scalar mass, gives \(gHg\ge0\). Consequently, as quadratic forms on the spectral subspace,

\[
\begin{aligned}
J^*HJ
&=B^{-1/2}F_ufHfF_uB^{-1/2}\\
&\le B^{-1/2}F_u(H+\mathcal R)F_uB^{-1/2}\\
&\le\frac{uN^2+C_m/N}{1-a_m(u)/K}\,F_u.
\end{aligned}
\tag{7}
\]

Every vector in the image is a finite Hermite combination tensored with the full fermion space, so all compressed Hamiltonian forms in this calculation are well defined. The source spectral subspace is finite dimensional by compact resolvent; the localization identity extends from the common form core by the bounded remainder. This justifies (7) without any commutation between \(F_u\) and \(Q\).

Let \(n_N(u)=\operatorname{rank}F_u\), and let \(n_N^{(K)}(u)\) count the eigenvalues at most \(uN^2\) of the exact singlet Galerkin compression \(P_KHP_K\). Min–max, first for compression and then for the trial subspace (6), proves

\[
n_N^{(K)}(u)\le n_N(u)
\le n_N^{(2K)}\left(
\frac{u+C_m/N^3}{1-a_m(u)/K}\right).
\tag{8}
\]

This is the new spectral cutoff sandwich. Uniformly for \(0\le u\le R\) and \(K\ge\max\{2,2a_m(R)\}\), its upward energy shift is at most

\[
\eta_{N,K}(R)=\frac{2a_m(R)R}{K}+\frac{2C_m}{N^3}.
\tag{9}
\]

Given \(R,\eta>0\), one finite occupation coefficient \(K\), independent of rank, therefore embeds every low-energy spectral subspace with \(u\le R\) into the oscillator window with energy increase at most \(\eta N^2\), for all sufficiently large ranks. The same isometry preserves exactly the entropy of every density supported in its source subspace. This strengthens the previously proved pressure-only cutoff approximation; it is not a rank-changing map.

## One thermally relevant subspace

The following finite-rank calculation specifies which spectral subspace a rank map needs to treat. It is a quantitative use of the already established spectral route, not a second proof of a new tail theorem.

Fix \(\beta>0\). The existing pressure bounds give constants \(A_{m,\beta}<\infty\) and \(c_m^{\mathrm{tr}}=27/4+9m^2/8\) such that

\[
\Pr_{\rho_{N,m,\beta}}\{H>RN^2\}
\le\exp\left\{N^2\left[
U_m(\beta/2)+\beta c_m^{\mathrm{tr}}-\frac{\beta R}{2}\right]\right\}.
\tag{10}
\]

Choose \(R\) so that the bracket is at most \(-1\), and enlarge \(R\), if necessary, above the uniform trial-energy upper bound. Then the low-energy trace \(Z_N^{\le R}\) satisfies

\[
0\le\log Z_N-\log Z_N^{\le R}
\le-\log(1-e^{-N^2}).
\tag{11}
\]

Partition \([0,R]\) into \(J\) intervals of width at most \(\delta\), with upper endpoints \(u_j\). Let

\[
b_N=\max_{1\le j\le J}
\left\{\frac{\log n_N(u_j)}{N^2}-\beta u_j\right\}.
\tag{12}
\]

At least one count is positive. A lower bound follows from the cumulative count at any one endpoint. An upper bound follows by bounding each energy bin with its cumulative count and its lower energy endpoint. Together with (11),

\[
0\le p_{N,m}(\beta)-b_N
\le\beta\delta+\frac{\log J-\log(1-e^{-N^2})}{N^2}.
\tag{13}
\]

Choose one maximizing endpoint \(u_N\), and set \(L_N=n_N(u_N)\). Thus one actual subspace of dimension \(L_N\), with Hamiltonian compression at most \(u_NN^2\), approximates the full pressure variational value to the error in (13). Its dimension counts complete singlets, including both fermion parities. Equation (7) replaces this subspace by a finite oscillator subspace of the same dimension and energy bound \((u_N+\eta)N^2\), without guessing its invariant-polynomial Gram matrix.

Only one of a fixed finite set of energy thresholds is needed at each source rank. Full convergence of the cumulative entropy function is a sufficient but stronger requirement than the transport condition below.

## Finite Gram certificate

Let \(\mathcal V\) be any finite-dimensional source space and let \(T:\mathcal V\to\mathcal H_{M}^{s}\) be a nonzero linear synthesis map into the actual rank-\(M\) singlet form domain. It can, in particular, have image in a finite oscillator compression. Define

\[
G=T^*T,\qquad D=T^*H_{M,m}T,\qquad
W=(\ker T)^\perp,\qquad r=\dim W.
\tag{14}
\]

For a form-domain image, \(D=T^*HT\) means the finite matrix defined by \(D(v,w)=\langle H^{1/2}Tv,H^{1/2}Tw\rangle\); it does not require operator-domain image vectors. All inverses and traces in this section are on \(W\). The polar isometry \(U=TG^{-1/2}\) gives the physical state \(\sigma=UU^*/r\), and hence the exact identities

\[
S(\sigma)=\log r,\qquad
\operatorname{Tr}(\sigma H_{M,m})
=\frac1r\operatorname{Tr}_W(G^{-1/2}DG^{-1/2})
=\frac1r\operatorname{Tr}_W(G^{-1}D).
\tag{15}
\]

The last expression is a finite trace of a product; it does not assert that \(G^{-1}D\) is Hermitian. Gibbs variation proves the quantitative certificate

\[
p_{M,m}(\beta)
\ge\frac{\log r}{M^2}
-\frac{\beta}{rM^2}\operatorname{Tr}_W(G^{-1}D).
\tag{16}
\]

No bound on the condition number of \(G\) is required in (15)–(16). A sufficient stronger test is the generalized form inequality \(D\le eM^2G\) on \(W\); the average-energy test in (16) is weaker. In particular, failure of a uniform near-isometry for invariant-polynomial restriction does not logically rule out (16). Very small Gram eigenvalues remain relevant through their energy pairing in \(D\), rather than through a condition-number bound alone.

This certificate is not an assertion that singular values cancel in every construction. They are retained exactly in \(\operatorname{Tr}(G^{-1}D)\). Estimating this trace on a large enough physical image is the missing input.

## Cofinal amplification target

Here is a rank-changing hypothesis stated entirely in terms of finite matrices. Fix \(m,\beta\). For every accuracy \(\varepsilon>0\), choose the finite energy grid in (12) with \(\delta\le\varepsilon\), and choose the isometric source compression with energy error at most \(\varepsilon\). For each sufficiently large source rank \(n\), let \(\mathcal V_n\) be that compressed source space, with \(\dim\mathcal V_n=L_n\) and source energy threshold \(u_n\le R\).

For every sufficiently large target rank \(M\), write \(q=\lfloor M/n\rfloor\). The proposed recovery must construct a synthesis map

\[
T_{M,n}:\mathcal V_n^{\otimes q^2}\longrightarrow\mathcal H_M^s
\tag{17}
\]

with form-domain image, preferably given in a finite oscillator basis. Its required estimates are

\[
\log\operatorname{rank}T_{M,n}
\ge q^2\log L_n-\varepsilon M^2,
\qquad
\frac{\operatorname{Tr}(G_{M,n}^{-1}D_{M,n})}
{M^2\operatorname{rank}T_{M,n}}
\le u_n+\varepsilon.
\tag{18}
\]

If source compression already spends \(\varepsilon\) of energy, a construction with an additional \(\varepsilon\) loss simply replaces the last bound by \(u_n+2\varepsilon\); the conclusion is unchanged. The important quantifier is every sufficiently large \(M\), after fixing \(n\). A comparison for one fixed multiplication factor alone does not supply it.

**Conditional theorem.** If (17)–(18) hold for every \(\varepsilon>0\), at all sufficiently large source ranks, then \(p_{N,m}(\beta)\) has a finite full-sequence limit.

**Proof.** Equations (16) and (18) give

\[
p_{M,m}(\beta)
\ge\left(\frac{qn}{M}\right)^2
\frac{\log L_n}{n^2}-\beta u_n-(1+\beta)\varepsilon.
\tag{19}
\]

Hold \(n\) fixed and take the full target lower limit \(M\to\infty\). Then \(qn/M\to1\), so (13) gives

\[
\liminf_M p_{M,m}(\beta)
\ge p_{n,m}(\beta)
-(1+2\beta)\varepsilon
-\frac{\log J-\log(1-e^{-n^2})}{n^2}.
\tag{20}
\]

Take a source subsequence realizing the pressure upper limit, then let \(\varepsilon\downarrow0\). The established finite-mass pressure bounds make both rank envelopes finite; (20) identifies them. This is a cofinal comparison and pays its error once, rather than summing one-color recovery costs. ∎

The power \(q^2\) in (17) is essential: it supplies the matrix-degree entropy normalization. Ordinary \(q\)-fold block replication gives only \(q\log L_n\), which disappears after division by \((qn)^2\) as \(q\to\infty\). The leftover \(M-qn<n\) colors are included in the target of (17); the theorem does not silently assume that they can be added freely.

The [tensor-color calculation](tensor-color-amplification.md) does retain all target modes and gives \(q^2\) source copies, but its output is ambient rather than an established target singlet state and its Yukawa and quartic expectations fail the required energy identity. The [correlated amplification analysis](correlated-color-amplification.md) improves that construction while proving an extensive energy deficit in its specified exact-marginal class in a mass-dependent low-temperature region. Neither therefore instantiates (17)–(18). Conversely, (18) allows correlations that change source marginals, kernel deletion of controlled exponential dimension, and a physical synthesis map whose Gram matrix is far from an isometry. These are the concrete remaining freedoms.

The companion [rank amplification criterion](singlet-rank-continuity.md#actual-gibbs-modulus), equation (20), now proves a quantitative forward pressure comparison under \(n\mapsto n+q\), with drop at most \(C_{m,I}(q/n)^{1/7}+\log(256n/q)/(n+q)^2\) for every \(1\le9q\le n\). Its complete [singlet recovery audit](singlet-rank-continuity-review.md#uniform-gibbs-refinement) verifies unchanged mass and coupling, every physical fermion mode, global geometric constants independent of the radial cutoff, and removal of that cutoff only in scalar variational inequalities. This is an actual pressure estimate, independent of the one-color response stress.

As a consequence, the synthesis hypothesis (17)–(18) can be weakened to target ranks \(M=qn\) only, provided it holds cofinally in \(q\) after fixing each source \(n\). Indeed, put \(r_M=n\lfloor M/n\rfloor\). Its remaining rank increment lies in \(\{0,\ldots,n-1\}\); for fixed \(n\), the companion forward estimate implies \(\liminf_{M\to\infty}(p_M-p_{r_M})\ge0\). The proof (19)–(20), first through the multiples and then through this comparison, is unchanged. The companion note also proves the alternative scalar criterion using multipliers two and three with geometrically summable errors. Neither criterion yet has the required global physical amplification.

## Literature boundary

[Raggio–Werner, *Quantum statistical mechanics of general mean field systems*, Definition II.1 and Theorem II.3](https://www.e-periodica.ch/cntmng?pid=hpa-001%3A1989%3A62%3A%3A1266) assumes tensor copies of a fixed single-system algebra, permutation-symmetric Hamiltonian densities, and approximation in operator norm by resymmetrized smaller-system densities. The extensive oscillator cutoff is a constraint on total occupation; it is not a tensor product of identically cut off color factors. Gauge singlet support is also not invariance under arbitrary permutations of oscillator factors. Consequently this theorem does not supply the physical synthesis map or either estimate in (18).

[Hiai–Mosonyi–Ohno–Petz, *Free energy density for mean field perturbation of states of a one-dimensional spin chain*, Theorem 3.4 and its setup in Sections 2–3](https://arxiv.org/pdf/0706.4148) starts from a finite-range translation-invariant quantum spin system and adds a mean-field perturbation. Color-index cycles of the BFSS commutator and Yukawa interactions do not provide that spin-chain structure. No identification of the full singlet trace with their trace has been established. These are scope checks, not a claim that no future quantum pressure theorem can apply.

The classical free-pressure and entropy results checked in the existing variational and singlet-moment notes likewise do not construct (17). In particular, invoking a variational entropy defined by a rank upper limit does not supply the lower recovery inequality in (20).

## Energy and remaining input

The unconditional addition here is (7)–(9), including entropy-preserving isometric compression of every exact low-energy spectral subspace; the companion note supplies the actual forward rank-pressure modulus. The new finite-matrix rank target is (17)–(18), justified by the exact Gram identity (15). Its outstanding estimate is specific: build enough physical rank-\(M\) vectors to retain \(q^2\log L_n-o(M^2)\) entropy, and control their average polar-normalized interacting energy to \((u_n+o(1))M^2\), uniformly through the cofinal target multiples. None of the formulas above proves that estimate.

Even a proof of this pressure target at all required \((m,\beta)\) would leave the separate energy issue. The existing spectral route already identifies adequate conditions: differentiability of the limiting pressure, or uniqueness of the maximizing energy in its upper-semicontinuous entropy variational formula. The cutoff isometry does not imply either. The subsequent mass-removal limit, finiteness after that removal, and the exact \(14/5\) coefficient remain unresolved.
