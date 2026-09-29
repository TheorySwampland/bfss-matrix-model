# Two-block Gauss heat review

The complete [Gauss heat source](two-block-gauss-heat.md), [entry](../ENTRY.md), and [problem](../input/problem.md) were read. The audit checks all thirty-one numbered equations, including the actual combined form, the residual projected heat comparison, the representation sum, and the moving-cutoff limit. The complete [bosonic squeeze](two-block-bosonic-squeeze.md), [Hessian derivative proof](two-block-squeeze-derivative.md), [fermion dressing](block-fermion-dressing.md), and their respective [bosonic](two-block-bosonic-squeeze-review.md), [derivative](two-block-squeeze-derivative-review.md), and [fermionic](block-fermion-dressing-review.md) reviews were also read. The earlier canonical connection and canonical heat arguments fix the physical normalization and domain input.

**Verdict: passed.** Equation (22) is a valid actual local singlet Dirichlet heat bound on the stated injective two-block tube. It retains the residual Gauss projection and the complete internal and fast spaces. Its scalar allowance is \(56000(N^2-1)/r^2\). The exact representation sum and all three charged-sector consequences, (26), (27), and (29), are consistent with that theorem. No mathematical correction to the completed source was required.

The projected-kernel mechanism and moving cutoff were independently derived before the source was written. The separate `trace_kernel_audit` reviewer subsequently read the full final source and independently passed equations (14)–(31), including the dimension denominator, degree-two coefficient, vacuum remainder, and exact Galerkin limit. The bosonic Hessian and fermion derivative estimates remain separately audited inputs; this review checks their combination and physical heat consequence.

## Combined physical form

The cap \(M\le R/64\) implies \(M\le r_0(C)/64\) at every allowed center. The common lower gap \(r=R-6M\ge16\) and narrower physical cone \(a_Y<r/4096\) imply the hypotheses of the previous canonical connection theorem and both dressing estimates. In particular, the bosonic row constant can be taken as the number \(v_*=720/4096\), independent of the internal and fast coordinates. A pointwise amplitude has not been used as an operator coefficient.

The conjugation directions in (6) are correct. The bosonic unitary maps the actual Gaussian to the reference Gaussian, whereas the fermionic unitary maps the reference negative band to the actual band; the latter therefore enters as its adjoint. The transformations act on independent fast factors. They commute with the internal Clifford coefficients, superpotential, and internal and center mass terms. The normal mass was already discarded and need not commute with the squeeze.

The combined connection is the derivative of this complete unitary, so the canonical internal supercharge identity acquires no curvature term. The inequality

\[
\mathcal E_{\rm total}\le2\mathcal E_B+2\mathcal E_F
\]

is valid without an assumption about cross-term cancellation. Comparing the complete squares and multiplying by the existing coefficient \(1/4\) gives exactly

\[
\frac14\mathscr D H_{{\rm int},m}^{\rm can}\mathscr D^*
\ge\frac18H_{{\rm int},m}^{\rm can}
-\frac12(\mathcal E_B+\mathcal E_F).
\]

The actual transformed bosonic excitation has gap at least \(29r_0/(32\sqrt2)\), and the transformed fermionic excitation has gap at least \(23r_0/32\). At the smallest permitted \(r_0=16\), the remaining coefficient of \(N_0\) in (10) is strictly larger than \(1/16\); it increases with \(r_0\). The scalar sum is

\[
802+\frac{286}{2}+\frac{110000}{2}=55945<56000.
\]

Since \(r_0\ge r\), these facts prove the reference number coefficient \(r/16\), the coherent internal coefficient \(1/8\), and the scalar allowance in (11). Both reference vacua are residual-trivial, including the relative central character of the filled fermionic band. The transformation intertwines the combined residual action on internal coordinates and fast states; pointwise commutation with the fast action at a fixed internal coordinate is neither required nor asserted.

## Physical domain and projection

Equation (11) is established before enlarging the transformed normal cone. Its physical Dirichlet domain can depend on the internal coordinate after the Kato map and squeeze. Zero extension then embeds that domain into the complete comparison fibers over \(\mathcal C_R\times\mathcal A_M\). The comparison coefficients and dressings exist throughout this product independently of physical normal-map injectivity.

All domains and maps are residual-equivariant, so extension intertwines the residual action and preserves its invariant subspace. The Gauss projection is retained in the comparison. No internal singlet restriction or ordinary internal trace has silently replaced it.

The chosen injective branch remains an input. Removing any additional finite block-label condition gives a favorable enlargement and introduces no extra factorial in the upper bound. No claim of injectivity on the enlarged comparison domain follows or is used.

## Positive projected diagonal

On a finite comparison bundle, the nonnegative operators \(\mathscr A\) and \(\mathscr B\) reduce the residual invariant subspace. The former differentiates only the center, while the latter differentiates only the internal coordinate. Golden–Thompson on that invariant subspace therefore has the positive sandwich in (14).

For fixed center, define

\[
T_t(C)=P_H e^{-t\mathscr B(C)}.
\]

Commutation with \(P_H\) gives \(T_t\ge0\) and \(T_{t/2}^*T_{t/2}=T_t\). Its internal diagonal kernel is consequently positive by the half-time Gram identity. The projector may be nonlocal in the internal coordinate. This positivity statement concerns the projected operator as a whole and does not assume positivity of individual gauge-twisted kernels.

Writing the actual half-time product kernel in the Hilbert–Schmidt norm, integrating its squared norm, and then using the two complementary semigroup identities gives (15). The residual action fixes the center, so the projected internal operator remains a direct integral in that variable. Neither separate exponential needs to be trace class on the joint Hilbert space, and the argument never uses unproved cyclicity of an unsymmetrized product.

The finite compressed center connection is unitary. Scalar-potential Feynman–Kac gives its kernel norm bound, and half-time factorization gives its positive diagonal. Thus (16) is an operator-order statement. Taking its trace against the positive internal projected diagonal proves (17), even when the two matrices do not commute.

This argument does not require positive ordered fermion path weights. The obstruction exhibited in the separate internal-path note is therefore compatible with the proof.

## Exact representation factor

At fixed center, the reference number is independent of the internal coordinate. Equation (18) is consequently an exact tensor factorization, with parameters \(u=\beta/8\) and \(s=\beta r/16\). No second Golden–Thompson inequality or scalar domination of the internal fermion potential is needed.

For an internal type \(V_\lambda\), total invariance selects its dual in the fast representation. The invariant tensor line in \(V_\lambda\otimes V_{\lambda^*}\) has dimension one. Therefore

\[
\mathcal Z_M^H(u,s)=\sum_\lambda Z_\lambda(u)w_{\lambda^*}(s)
\]

contains internal multiplicity traces, without a factor \(\dim V_\lambda\). The internal central action is trivial; the balanced reference vacuum ensures that the fast zero sector also has trivial central and semisimple action. Its contribution is exactly \(Z_0(u)\), the product of the two internal singlet Dirichlet traces.

The reference fast representation has \(16n_1n_2\) bosonic modes and the same number of fermionic excitation modes. This gives \(\mathfrak F(s)=\coth(s/2)^{16n_1n_2}\). The sixteen remaining real relative-center fermions give the separate factor \(256\), with no duplication of internal or cross fermion states. The center kinetic and mass coefficients yield frequency \(m\), hence the factor \([2\sinh(\beta m/2)]^{-9}\). These normalizations verify (22).

Equivariant internal Dirichlet enlargement can be applied within each representation type if full-coordinate positive-mass multiplicity traces are desired. It does not replace charged types by the trivial type.

## Charge and vacuum remainder

The reference degree representation embeds in tensor powers of cross-root representations, so the previously proved Casimir and endpoint-count bounds apply to its bosonic and fermionic sectors together. For two blocks, the highest-weight degree lower bound reduces to \(2\max(h_1,h_2)\). Dualizing preserves this value and the Casimir. Thus every relevant degree is at least \(p_\lambda\) in (24).

Separating the Boltzmann exponent proves the first inequality in (25). Its second inequality follows from the nonnegative full-trace sum

\[
\mathfrak F(\alpha s)
=\sum_\mu\dim V_\mu\,w_\mu(\alpha s).
\]

The denominator \(\dim V_\lambda\) is therefore correct. Equation (26) follows term by term. Replacing its weight \(Z_\lambda/\dim V_\lambda\) by the larger full internal weight \(\dim V_\lambda\,Z_\lambda\), and choosing \(\alpha=1/2\), gives exactly the \(r/32\) penalty and \(\coth(\beta r/64)\) factor in (27). Introducing the penalty only after the representation sum avoids a separate nonlocal form-domain claim on the original tube.

Every single fast excitation has one of two opposite nonzero relative central charges. Since the reference vacuum is neutral, a neutral positive degree must be even and at least two. At degree two, the opposite-orientation sectors contribute

\[
64\,(\mathcal W\otimes\mathcal W^*)\quad\text{from two bosons},
\qquad
64\,(\mathcal W\otimes\mathcal W^*)\quad\text{from two fermions},
\]

and \(128\) further copies from mixed statistics. Opposite orientations are distinct summands of each one-particle space, so there is no additional symmetric- or exterior-square factor. Their sum is \(256\) copies. Decomposing each block endomorphism representation as \(1\oplus\mathrm{adj}\) verifies (28) and the exact expression (29), including the convention that a rank-one block has no adjoint term.

Equation (30) subtracts only the unique degree-zero fast vacuum. All remaining contributing terms, including excited fast singlets, have degree at least two. Splitting their Boltzmann factors and using the same dimension bound proves both remainder inequalities. At fixed rank and fixed internal domain, the finite ordinary internal heat trace gives the stated large-separation convergence. There is no rank-uniform estimate in this step.

## Moving cutoff and closure

The moving projection \(P_j(C)\) is independent of the internal coordinate, residual-equivariant, and reduces the reference number operator. It therefore also commutes with the canonical internal operator. It does not generally commute with the center connection or the full comparison Hamiltonian.

For a section in its range, orthogonal decomposition of the full center derivative gives (31). The second square includes the derivative of the moving projection and is the nonnegative Born–Huang form. The first square defines a finite-dimensional unitary connection. Dropping the second square is valid for the finite heat upper bound; all terms remain residual-equivariant.

At fixed center, the restricted \(\mathscr B_j\) still has the exact factorization (18). Keeping the complete cross fermion space and increasing only the bosonic degree gives increasing truncated representation multiplicities. There is no need to approximate the reference excitation by a different operator or invoke fiber min–max for these multiplicities.

The source takes its limit using the exact restricted forms, including both squares in (31). This distinction is essential: convergence of the lowered finite-connection operators used to estimate the traces is not asserted or needed.

On compact base patches, a smooth scalar dilation and orthogonal frame change make the Hermite projection fixed. Differentiating them introduces at most quadratic creation-annihilation generators. The dressed bosonic center connection has the same polynomial property, and the fermionic coefficients are finite matrices. Hermite expansions of compact-base Schwartz sections therefore converge in the required polynomial-operator graph norms, including the differentiated projection. This proves the combined form-core approximation rather than only a pointwise fast-space approximation.

The comparison Friedrichs form is exhausted by these exact Galerkin forms and residual-invariant Dirichlet base exhaustions. Strong semigroup convergence and lower semicontinuity of the positive trace pass the compression-independent bound to the full invariant Hilbert space. Compact-base construction avoids requiring a uniform upper frequency bound at arbitrarily large center separation.

Finally, the compact-core lower bound controls the norm of the nonnegative comparison form by the shifted physical form norm. A physical-core sequence Cauchy in the latter is therefore Cauchy after coordinate transformation and zero extension in the former. Closedness extends (11) to the physical Dirichlet closure. The complete internal Hamiltonian, rather than a destabilized signed multiplication term, is retained in this passage.

## Scope

The theorem is an actual physical local two-block result for positive mass and inverse temperature, with the stated amplitude cap, narrow normal cone, and selected injective branch. Its scalar cost and separation requirements are independent of the mass. Every fast state is included, and every internal representation compatible with residual invariance remains in the exact sum.

The vacuum term is a product of singlet traces; the complete projected factor is not. Already its degree-two term contains the actual internal adjoint multiplicity traces. The source supplies no bound on those charged traces sufficient for a singlet recurrence, no complete collision cover or localization sum, and no mass-uniform bound for the complete physical thermal energy. Its fixed-rank large-separation limit cannot be exchanged with the prescribed first rank limit. The final scope correctly leaves the original research problem unresolved.
