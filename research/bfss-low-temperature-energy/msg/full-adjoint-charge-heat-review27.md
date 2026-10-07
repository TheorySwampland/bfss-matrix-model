# Full adjoint charge heat review

Lacia read the entire [full source](full-adjoint-charge-heat27.md), including every proof paragraph, all 18 numbered displays, and its final scope. For this audit Lacia also read the complete 22-display [soft-minimum Hardy source](soft-minimum-inertia-hardy27.md) and its [full review](soft-minimum-inertia-hardy-review27.md), the complete 16-display [actual adjoint localization source](adjoint-gibbs-spectral-localization27.md) and its [full review](adjoint-gibbs-spectral-localization-review27.md), and the complete [full-inertia Hardy source](full-inertia-logdet-hardy27.md) and its [full review](full-inertia-logdet-hardy-review27.md). The cited [radial entropy-localization proof](../work/radial-core-reduction.md) was read in full. The complete [adaptive source](adaptive-inertia-charge-heat27.md), its [review](adaptive-inertia-charge-heat-review27.md), and its word-frame inputs had already been read and checked in the preceding full audit. The original [entry](../ENTRY.md) and [problem](../input/problem.md) were reread.

**Verdict: accepted.** No mathematical correction is required. The proof compares the unrestricted physical adjoint multiplicity trace and original full-singlet trace at the same mass, rank, coupling, and inverse temperature. Its upper logarithmic error is \(O_{m,I}(N^{3/2}\log N)\), and its lower logarithmic error is \(O_{m,I}(1)\), uniformly for all \(N\ge2\) in the reverse direction.

The root developed and wrote the uniform assembly and reverse comparison. Lacia checked the complete argument independently. The same existing focused collaborator separately read every paragraph and all 18 displays, both new input sources and their reviews, and the cited entropy argument, and also accepts the complete proof without a mathematical edit. This is the sole consolidated full-source review for this theorem. The verification is distinguished from shared development of its inputs; it does not claim blind independent discovery of those inputs.

The final accepted source has SHA256 `5f164ed2f17fa7a19ab97842e713f4932834b3e0337ace555acc2c2cd0f77814`. Its final provenance paragraph and review link were reread after the complete mathematical audit; that final change alters no proof statement. The accepted soft-minimum source has SHA256 `0b1ea76ef046e80fd548b9447ac6d42fbc19f9f54e9d88e1cce3a84bfb483bd5`, and the accepted actual adjoint localization source has SHA256 `ec23f0eee18fdf11a2b8ea5bfa54a9a4615d87186ff556a91388671de5f51906`. Both input hashes match their completed full reviews.

## Physical statement

Displays (1)–(3) use two actual invariant Hilbert spaces with the original complete fermion fiber. The external traceless matrix factor carries conjugation, so its invariant tensor product realizes the adjoint multiplicity space. Its physical trace has no carrier-dimension factor \(d=N^2-1\). The same componentwise regulated Hamiltonian acts in both spaces. The positive mass ensures the semibounded closed forms and finite heat traces needed throughout, without requiring positivity of the massless charged operator.

Both traces in (1) are unrestricted in the original configuration space. The upper bound in (2) is asserted only for sufficiently large rank, as required by the growing-index parameter choice. The reverse construction is valid at every \(N\ge2\). These two statements imply (3) uniformly on the specified compact positive inverse-temperature interval. The normalized difference tends to zero; the source correctly does not infer a limit for either free-entropy sequence.

## Uniform Hardy input

The admissibility condition in (4) is exactly the condition of the new soft-minimum theorem. Its proof and constants were independently recomputed. For the regularized inverse-power trace, the convex weights give

\[
|\nabla F_\delta|^2\le8U_\delta,
\qquad
U_\delta\ge d^{-1/p_N}(\lambda_1+\delta)^{-1}
>\tfrac12(\lambda_1+\delta)^{-1}.
\]

The first estimate uses a weighted average, so it carries no factor \(k\). The second follows from the power-mean inequality and \(\log d<p_N/2\).

The eigenvalue Hessian has the stated negative diagonal term, positive \(p_N|\nabla F_\delta|^2\), and negative pair divided differences. For a pair \(a<b\), the geometric-sum estimate bounds its subtraction by \(16(p_N+1)f_a\). Pairs within the first \(k\) indices therefore cost at most \(16(p_N+1)(k-1)U_\delta\). Mixed pairs whose smaller eigenvalue is at most \(g/16\) use the exact adjoint commutator contraction and cost at most \(48NU_\delta/5\).

On the weak support \(\lambda_1,\delta\le g/512\), every remaining pair has lower-index weight at most \((16/g)16^{-p_N}\). Counting at most \(d^2\) pairs and using \(p_N+1\le4N\), \(16^{-p_N}\le(2N)^{-8}\) gives a total remainder at most \(4/(N^3g)\le1/g\). Thus the diagonal and low-pair cost is at most \((16k-8)(p_N+1)U_\delta\le8NU_\delta\), and the resulting Laplacian is at least \(18NU_\delta-1/g\).

The exponent \(9N/8\) in the ground-state function gives the local reciprocal bound with gradient coefficient \(16/(81N^2)\) and scalar remainder \(2/(9Ng)\). The single smallest-eigenvalue partition has IMS cost at most \(65536/g\). Its global scalar coefficient is bounded by

\[
1024+\frac{16\cdot65536}{81N^2}+\frac2{9N}<5000,
\qquad N\ge2.
\]

This checks precisely (5), including the physical conversion to \(32/(81N)\) on \(T\), and verifies that its scalar remainder has no hidden factor \(k\), \(p_N\), or \(\log N\).

All regularized functions are smooth at repeated and zero inertia eigenvalues before any limit is taken. The ground-state identity first proves reciprocal integrability for compact tests meeting the singular set. Form closure and the subsequent inverse-inertia cutoff then give the complete Dirichlet domain and density away from \(\lambda_1=0\). Thus the domain assertion used after (5) is not circular and remains valid for the growing \(k\) and arbitrary positive \(g\) in (4).

## Uniform adaptive assembly

The exact word frames, their sampled lists, the radial partition, and the partition in the smallest inertia eigenvalue are constructed on ambient capped positive-inertia domains. They can be fixed before imposing \(\mathcal D_{k,g}\). The new region changes the support of the source vectors and the Hardy inequality available on that support; it does not change the frame derivative or ancillary multiplicity estimates. This justifies reuse of the complete adaptive construction with constants independent of \(k\) and \(g\).

The pointwise derivative rows before Hardy have exactly the three sizes stated after (7). Their physical kinetic normalization is \(1/(2N)\). Inserting (5) makes the main singular row contribute a kinetic allowance \(C(1+e^{-1})\mathcal L_N/N\) and scalar allowance \(C(1+e^{-1})\mathcal L_N/g\). The spectral-cutoff and ancillary reciprocal terms contribute only order \(N^{-2}\) to the kinetic coefficient. The radial ancillary coefficient in (8) is \(1/N\); the original confinement bound absorbs it with coefficient \(O_{m,I}(N^{-2})\) on the shifted source form. All remaining scalar terms are bounded by \(C_I(1+e^{-1})\mathcal L_N(1+g^{-1})\).

Consequently (7) is a uniform finite-parameter form estimate, rather than an extrapolation of a fixed-gap asymptotic result. Its common shift is the original \(B_N=32d/m^2\). The coefficient of the shifted source form remains independent of \(g\), and the only scalar dependence on the spectral threshold is the explicit \(g^{-1}\).

The pointwise external isometries and square partitions preserve every original scalar potential and the full signed Yukawa expectation. Their operator-row bounds retain arbitrary entanglement with the fermion fiber. The ancillary trace in (6) includes the entire sampled word multiplicity and both shell indices; the double summability bound is below four.

Strict margins inside every cap and frame threshold permit target zero extensions on the compact core. The density supplied by (5) then includes the zero-inertia set. Applying the shifted form estimate to differences of core approximants extends the countable isometry and its entire ancillary energy to the source Friedrichs domain. None of these steps requires a smooth spectral boundary.

Min–max through this exact closed form isometry gives the actual Dirichlet heat comparison. Integrating the original full-singlet energy bound from \(u=\beta/(1+\eta_N)\) to \(\beta\) gives exactly (9). In particular, this step does not replace a Dirichlet heat trace by a position-restricted Gibbs trace.

## Actual adjoint Gibbs removal

The actual localization input first proves a charged kinetic estimate independently of any charged-to-singlet heat ratio. The normalized physical trial is the invariant fermion vacuum tensored with the one-quantum Gaussian and the covariant external matrix \(X_1\). Its normalization follows from \(d/(2N\omega)\). Its kinetic and scalar-mass means are \((9d+2)\omega/4\) and \((9d+2)m^2/(4\omega)\).

The quartic mean was independently checked against the original ordered-pair normalization. Each of the 72 nonzero ordered pairs contributes \(d/(8\omega^2)\) before weighting. Exactly sixteen involve \(X_1\), and Gaussian integration by parts increases each of those means by \((d+2)/d\). The resulting quartic mean is \((9d+4)/\omega^2\). The invariant fermion vacuum contracts the color indices proportionally to \(\delta_{ab}\), giving zero Yukawa mean pointwise. At \(\omega=2\), the trial energy is exactly \(d(27/4+9m^2/8)+2+m^2/4\).

Spectral Jensen gives the actual adjoint lower heat bound. The oscillator upper bound temporarily enlarges to the ambient external tensor product, so its factor \(d\) is legitimate there and is not inserted into the physical trace definition. These bounds and convex temperature secants prove the actual unrestricted adjoint energy and kinetic bounds uniformly on every required compact interval, including the enlarged interval used by the reverse comparison.

The full-inertia Hardy input was independently checked through its regularized proof. Its ordered pair contraction gives \(\Delta\log\det(\mathcal I+\epsilon)\ge(24-8\sqrt2)N\operatorname{Tr}(\mathcal I+\epsilon)^{-1}\). Bessel's inequality gives the full logarithmic-gradient coefficient \(8N\), with no factor \(d\). Optimizing the ground-state exponent and dividing by the physical \(2N\) proves \(T\ge(11-6\sqrt2)\operatorname{Tr}_{\rm ad}\mathcal I^{-1}\). The regularization and form closure cover the whole ambient kinetic domain, including the charged coefficient space.

Applying that bound to the actual adjoint Gibbs density gives its spectral probability estimate. On \(\lambda_{k+1}<2g\), at least \(k+1\) inverse eigenvalues contribute \(1/(2g)\). Therefore the discarded probability is at most \(2C_TN^2g/[c_H(k+1)]\), where \(c_H=11-6\sqrt2\). The invariant sine/cosine cutoffs map into the two actual Dirichlet form domains. Their weak derivatives across crossings satisfy the stated IMS allowance \(4\pi^2/(Ng)\), supported on the transition band.

The entropy-localization direction and normalization were checked directly. The cutoff map is an isometry, binary pinching increases entropy, and the summed branch energy is the original Gibbs energy plus the IMS work. The two Gibbs variational inequalities therefore imply

\[
\log Z_a-\beta\langle W_{\rm IMS}\rangle
\le h(p)+(1-p)\log Z_{\rm good}+p\log Z_{\rm bad}.
\]

Dirichlet min–max gives \(Z_{\rm bad}\le Z_a\), leaving

\[
(1-p)\log(Z_a/Z_{\rm good})
\le h(p)+\beta\langle W_{\rm IMS}\rangle.
\]

This keeps the actual adjoint numerator and cancels the complementary free entropy against that same partition function. Finite shifted branch energies and the binary pinching bound justify all entropy terms. A retained probability at least one half is sufficient.

With the stated fixed \(a_{m,I}>0\), the choice in (10) is admissible at sufficiently large rank. The floor inequality \(k_N+1>N/[2(p_N+1)]\) gives both strict bounds in (11), so \(g_N^{-1}=O_{m,I}(N\mathcal L_N)\) and \(N/(k_N+1)=O(\mathcal L_N)\). The actual localization theorem then gives (12) at this same \(\beta\), uniformly in the growing spectral index. Its cost is \(O_{m,I}(\mathcal L_N)\).

For \(e=\mathcal L_N/\sqrt N\), eventually \(e\le1\) and \((1+e^{-1})\mathcal L_N\le2\sqrt N\). Inserting this and (11) into the uniform form estimate proves

\[
\eta_N=O_{m,I}(\mathcal L_N/\sqrt N),
\qquad
c_{N,g_N}
=O_{m,I}(\eta_NN^2+\sqrt N\,g_N^{-1}+\sqrt N)
=O_{m,I}(N^{3/2}\mathcal L_N).
\]

This verifies (13) and the final parameter balance. Adding the actual full-to-Dirichlet logarithmic ratio in (12) to the Dirichlet-to-singlet ratio in (9) proves the unrestricted upper bound in (2), with the same original mass and temperature.

## Reverse comparison

The coefficient of (14), viewed in its \(D=9d\) real spatial-color coordinates, is exactly \(x/|x|\). Thus the map is an exact isometry into nine adjoint multiplicity copies. Conjugation covariance of each \(X_I\), together with the original equivariance of the fermion-valued singlet test, proves physical support of every component. There is no use of an ambient adjoint trace in this construction.

The first identity in (15) is an exact scalar zero, not merely a real-part cancellation after tracing the fermions. Differentiating the unit radial vector gives squared derivative row \((D-1)/r_X^2\). Therefore the kinetic cross term vanishes for arbitrary full-fermion coefficients. The ordinary Euclidean Hardy constant \(4/(D-2)^2\), with the physical kinetic coefficient, gives exactly

\[
T[Jf]\le(1+\alpha_N)T[f],
\qquad
\alpha_N=\frac{4(D-1)}{(D-2)^2}.
\]

All original multiplication expectations are preserved, so \(T\le H+B_N\) yields (17).

The radial Hardy bound first applies on the full Euclidean Sobolev domain and makes its inverse-radius integral finite. Radial cutoffs then give form-core density away from the origin. On compact supports the original potentials are bounded; their form terms converge under the same approximation. The shifted estimate extends \(J\) to the entire original singlet form domain. Thus the origin is not an added boundary in (17).

For \(N\ge2\), \(D\ge27\), so \(\alpha_N<1\), and \(\alpha_NN^2\) is uniformly bounded. Min–max from the singlet into the direct sum of nine unrestricted adjoint spaces has the direction shown in (18):

\[
Z_s(\beta)\le9e^{u\alpha_NB_N}Z_a(u),
\qquad u=\frac{\beta}{1+\alpha_N}.
\]

The actual adjoint energy bound, proved separately above and used on \([\beta_-/2,\beta_+]\), returns the original inverse temperature at cost \(u\alpha_N\mathcal E_{a,m,I}N^2\). Together with \(\alpha_NB_N=O_m(1)\), this proves the uniform \(O_{m,I}(1)\) reverse logarithmic bound for every \(N\ge2\). The factor nine is precisely the number of target copies and contains no unrecorded carrier multiplicity.

## Scope and verification

The proof removes both the radius cap and the spectral boundary from the final comparison. Its numerator and denominator are the actual unrestricted physical multiplicity traces of (1), with the original regulator and complete fermion space. It requires no metastable selection, additive energy subtraction, conditional Gibbs kinetic assumption, or dimension correction to the final traces.

The theorem concerns the single external adjoint at fixed positive mass and a compact positive inverse-temperature interval. It does not yet compare an arbitrary representation mixture in the full rank-defect problem, determine the sign of that problem's combined interaction term, establish the full rank-pressure or energy limit, control the mass-removal limit, or derive the requested low-temperature coefficient. The final source states each of these limitations. A uniformly vanishing normalized free-entropy difference alone does not establish convergence of either sequence or of its temperature derivatives.

All 18 display tags are consecutive. Math and environment delimiters, local links, and whitespace checks pass. The same existing collaborator independently confirmed those checks after its complete substantive audit and wrote no additional review artifact.
