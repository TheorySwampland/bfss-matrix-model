# Quantum planar source check

Bounded primary-source check, 2026-10-07. Target: full-sequence existence of \(N^{-2}\log\operatorname{Tr}_{\mathrm{singlet}}e^{-\beta H_{N,m}}\) at fixed \(m,\beta>0\), with the Hamiltonian and ordinary trace in [the problem](../input/problem.md). None of the concrete results below supplies that conclusion. This records the scope of the checked results, not an assertion that the literature contains no applicable theorem.

## Gibbs-type candidate

David Jekel, [*Information Geometry for Types in the Large-n Limit of Random Matrices*, Proposition 5.7, Definition 5.1 and equation (5.1)](https://link.springer.com/article/10.1007/s00220-025-05451-x), published 3 October 2025, is a recent rigorous candidate beyond ordinary moment laws. Its hypotheses fix a free ultrafilter \(\mathcal U\), a finite number \(r\) of matrix variables, and a real scalar definable predicate \(\varphi\) for tracial von Neumann algebras that is \(c\)-strongly convex for some \(c>0\). In particular, \(\varphi-c\|\cdot\|_2^2/2\) is convex. The matrix measure is

\[
d\mu_n(X)=Z_n^{-1}\exp[-n^2\varphi^{M_n}(X)]\,dX,
\qquad X\in M_n(\mathbb C)^r.
\]

The proposition identifies a unique Gibbs type maximizing \(\chi_{\mathrm{full}}^{\mathcal U}(\nu)-(\nu,\varphi)\). The pressure expression in (5.2) uses \(\lim_{n\to\mathcal U}[n^{-2}\log Z_n+2r\log n]\). Here “full” refers to model-theoretic types, and the entropy derives from Lebesgue-volume microstates; it is not full-singlet quantum von Neumann entropy.

The BFSS application fails two separate checks. The bare bosonic potential has Hessian eigenvalue \(N(m^2-2R^2)\) on the two-matrix slice in [planar-existence.md](../work/planar-existence.md#why-a-direct-convexity-route-fails), so positive mass does not supply the theorem's convexity. More fundamentally, no representation of the interacting singlet heat trace by the displayed scalar measure has been established. Its quantum kinetic term, Clifford-valued Yukawa coupling, and singlet projection cannot simply be omitted from the variational value. The [finite singlet compression](../work/planar-variational-route.md) preserves these ingredients but does not produce a strongly convex scalar predicate of fixed matrix arity. Even a Gibbs-type construction at a chosen ultrafilter would require an additional argument identifying one BFSS pressure value for all rank subsequences.

## Hamiltonian source

[Agarwal, Akant, Krishnaswami and Rajeev, *Collective Potential for Large-N Hamiltonian Matrix Models and Free Fisher Information*, Sections 3.2–3.4, equations (57)–(62)](https://www.cmi.ac.in/~govind/cv/publications/gsk-papers/coll-potn-fisher-info-2003-ijmp.pdf), directly treats bosonic matrix quantum mechanics. Its collective Hamiltonian has a free-Fisher-information potential, and minimizing that potential gives a ground-state variational problem. It does not establish the requested ordinary finite-temperature full-singlet pressure limit with BFSS fermions. In particular, minimizing a collective ground-state potential does not supply the extensive thermal entropy.

The earlier [Akant, Krishnaswami and Rajeev, *Entropy of Operator-valued Random Variables: A Variational Principle for Large N Matrix Models*](https://arxiv.org/abs/hep-th/0111263), concerns invariant observables of scalar matrix probability distributions and a variational action for factorized Schwinger–Dyson equations. “Operator-valued random variables” means that the random variables are matrices; it does not state an extension to a Clifford-operator-valued Schrödinger potential and its quantum thermal trace. This title therefore does not remove the representation gap above.

## Constructive cross-check

[Krajewski, Rivasseau and Sazonov, *Constructive Matrix Theory for Higher Order Interaction II*, Theorem II.1 and equations (II.1)–(II.4)](https://arxiv.org/abs/1910.13261), proves absolute convergence and rank-uniform analyticity of a loop-vertex expansion for

\[
F_N(\lambda)=N^{-2}\log\int e^{-N\lambda\operatorname{Tr}H^{2p}}\,d\mu_{\mathrm{GUE}}(H),
\qquad p\ge2,
\]

on \(0<|\lambda|<\eta\), \(|\arg\lambda|<\pi-\epsilon\), for sufficiently small \(\eta\) independent of \(N\). The theorem is for one scalar Hermitian-matrix integral with an even monomial interaction. It does not cover the interacting nine-matrix quantum singlet trace; a rank-uniform analytic bound alone also must not be relabeled a full-sequence limit theorem. This is a distinct constructive mechanism, but extending it to arbitrary fixed small scalar mass, fermions, quantum time and the singlet trace would be new work.

The search therefore adds a precise recent Gibbs-type scope check and rules out two tempting interpretations of older matrix variational/constructive results. It does not change the unresolved fixed-mass pressure-existence status.

## Verification

The research lead read this complete note and independently opened the primary sources. Definition 5.1, equation (5.1), Proposition 5.7 and its pressure identity were checked in Jekel's published article; the collective Hamiltonian and ground-state discussion in equations (57)–(62) were checked in the Hamiltonian paper; the model definitions and Theorem II.1 were checked in the constructive paper. The older variational paper's stated scope was also checked. These are targeted hypothesis and conclusion checks, not independent proofs of the external theorems. No correction to this bounded applicability assessment was needed.
