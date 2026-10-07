# Adjoint Gibbs spectral localization review

Lacia read the complete [source](adjoint-gibbs-spectral-localization27.md), including all sixteen numbered displays, its trial-state calculation, entropy argument, and final scope. The reviewed source has SHA256 `ec23f0eee18fdf11a2b8ea5bfa54a9a4615d87186ff556a91388671de5f51906`. The complete twenty-two-display [full-inertia Hardy source](full-inertia-logdet-hardy27.md), its accepted [review](full-inertia-logdet-hardy-review27.md), and the complete [radial core reduction](../work/radial-core-reduction.md), including its entropy localization argument, were also read. This is the sole full-file review of the present source, performed after its completion by an existing collaborator. No further reviewer was added.

**Verdict: accepted.** No mathematical correction is required. The source proves an actual unrestricted adjoint-Gibbs kinetic bound and its stated localization to an actual Dirichlet spectral region. It does not assume a charged kinetic estimate or import a singlet-state probability bound.

## Trial and energy check

The physical space in (1) is the adjoint multiplicity realization. The componentwise coercivity estimate applies before and after the external tensor product and gauge restriction. The temporary factor \(d\) in the oscillator upper bound (3) is exactly the external dimension incurred by enlarging to the ambient space; it is absent from the definition of the multiplicity trace. Compact resolvent and heat finiteness follow by indexed min–max and the oscillator comparison, without exponentiating an operator inequality.

The vacuum obtained by pairing Majorana species is invariant under the color action. Conjugation covariance of \(X_1\) then makes (4) an invariant vector in the indicated full fermion and external adjoint space. The Gaussian expectation \(d/(2N\omega)\) of \(\operatorname{Tr}X_1^2\) gives exactly its normalization. Each external component is a one-quantum oscillator wavefunction, giving \((9d+2)\omega/4\) and \((9d+2)m^2/(4\omega)\) in (5).

For the quartic term, exactly sixteen of the seventy-two ordered nonzero commutator pairs contain the first spatial matrix. Each is homogeneous of degree two in that matrix's \(d\) Gaussian coordinates, and Gaussian integration by parts increases its mean by \((d+2)/d\). Since an individual ordered pair contributes \(d/(8\omega^2)\), the total additional mean is \(4/\omega^2\). This verifies \((9d+4)/\omega^2\). The vacuum's fermion two-point color contraction is proportional to \(\delta_{ab}\), so its Yukawa expectation vanishes pointwise even after the external matrix weighting. At \(\omega=2\), the complete mean is exactly \(d(27/4+9m^2/8)+2+m^2/4\). Spectral Jensen therefore gives (7).

The two heat bounds control \(|\log Z_{\rm adj}|\) uniformly by \(CN^2\) on the required interval and its half-temperature extension. Convexity gives the secant inequality in (8) with the displayed direction. A shift by \(B_N\) supplies nonnegative energy and justifies differentiation from nearby-temperature trace finiteness. Finally \(T\le H_{\rm adj}+B_N\) proves (9). No positivity statement for the massless charged Hamiltonian is used.

## Hardy and cutoff check

The cited full-inertia theorem is an ambient form inequality with the original coefficient \(1/(2N)\). Its constant \(c_H=11-6\sqrt2\) therefore applies to the complete charged coefficient space without a dimension factor. Finite kinetic mean permits its summation over the Gibbs density matrix. The inertia determinant has a null singular set, which also has zero position probability for this normal density matrix.

On \(\{\lambda_{k+1}<2g\}\), the first \(k+1\) inverse eigenvalues sum to at least \((k+1)/(2g)\). This gives (10) with precisely \(2g/[c_H(k+1)]\). It uses the actual unrestricted adjoint Gibbs state.

The singular values of \(L_X\) are two-Lipschitz, including at crossings. Their squares obey \(|\nabla\lambda_{k+1}|^2\le16\lambda_{k+1}\) almost everywhere. The sine/cosine square partition has summed squared derivative \(\pi^2|\nabla\lambda_{k+1}|^2/(4g^2)\) on the transition band. Dividing by \(2N\) and using \(\lambda_{k+1}<2g\) gives exactly \(4\pi^2/(Ng)\) in (12). Outside that band the weak gradients vanish.

The good and bad cutoffs are positive precisely inside their respective open spectral regions. On a compact form-core vector, replacing either cutoff by \((\chi-\eta)_+\) puts its support compactly inside that open set. Uniform convergence and dominated convergence of the weak gradients, using the almost-everywhere zero gradient on \(\{\chi=0\}\), give kinetic convergence; local multiplication bounds give convergence of the original interaction forms. Subsequent core approximation and gauge averaging establish the entire Dirichlet form-domain assertion. No eigenvalue simplicity, boundary regularity, or interchange of a position cutoff and heat exponential is required.

## Entropy and scope check

The cutoff map into the two actual Dirichlet spaces is an isometry. Its image state has the original entropy, while binary pinching increases that entropy by at most \(\log2\). IMS gives the sum of localized energies as the original energy plus the positive allowance in (12). The Gibbs variational principle in each branch therefore gives (13) with the correct sign. Shifted finite energy and binary pinching control each nonzero branch's energy and entropy, so all terms are legitimate.

Dirichlet min–max yields \(Z_{\rm bad}\le Z_{\rm adj}\). Substitution in (13) leaves
\((1-p)\log(Z_{\rm adj}/Z_{\rm good})\le h(p)+\beta\langle W_{\rm IMS}\rangle\).
Thus the complementary free entropy cancels against the same original partition function. Since \(p\le t\le1/2\), monotonicity of binary entropy and \(1-p\ge1-t\) give precisely (14). The lower bound there is the separate Dirichlet inequality \(Z_{\rm good}\le Z_{\rm adj}\).

The choice (15) makes \(t\le1/2\), uniformly in the allowed ranks and spectral indices. Its IMS contribution satisfies \(t/(Ng)=2C_TN/[c_H(k+1)]\), proving (16) with cost \(O_{m,I}(1+N/(k+1))\). Both stated growing-index examples have the claimed powers. A retained probability bounded below by one half suffices; no tail estimate tending to zero is necessary.

The final distinction is correct: the denominator in (16) is an actual adjoint Dirichlet trace, so a separate comparison with the original singlet trace can be added. This source does not provide that charged-to-singlet comparison, and it explicitly retains the possible extensive allowance \(k/g\) in such a later argument. Its fixed-mass scope, provenance, and absence of a prescribed thermal-limit claim match the proof.
