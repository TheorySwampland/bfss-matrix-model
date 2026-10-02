# Mesoscopic normal recovery

A corner state with the established radial support and a charge cutoff of order \(n^2\) can be recovered as a full \(SU(n+q)\)-singlet state with \(q=O(\sqrt n)\), entropy loss \(o(n^2)\), and complete Hamiltonian cost \(o(n^2)\). The construction uses the same compact, separately Gram-normalized full normal state for its support, corner derivative, orbit derivative, geometric density, quartic, mass, and Yukawa estimates. It does not give recovery at fixed positive \(q/n\) or prove any rank-sequence limit.

The complete [entry](../ENTRY.md) and the prescribed [problem](../input/problem.md) were read. The inputs are the reviewed [full normal cutoff](mesoscopic-screen-cutoff.md), [corner derivative](mesoscopic-corner-derivative.md), [orbit and geometric kinetic estimate](mesoscopic-orbit-kinetic.md), and [complete multiplication estimate](mesoscopic-screen-potential.md). The finite spectator family and its localization are supplied by [Translated expander gap](translated-expander-gap.md). The representation and entropy pairing are those in [Adaptive partial screen](radial-screen-control.md).

The complete equations (1)–(17), the common-state construction, entropy, form-domain extension, and explicit parameter rate pass the [independent assembly review](mesoscopic-normal-recovery-review.md).

## Input and conclusion

Fix \(A_0,K,E_0>0\) and the prescribed mass \(m>0\). Let \(9q\le n\), \(M=n+q\), and

\[
q^2\le A_0n.
\tag{1}
\]

Let \(\rho\) be an \(SU(n)\)-invariant corner density matrix, with all original corner fermions retained, finite entropy, and finite Hamiltonian form expectation. It need not be a singlet. In its input expectations, \(H_{n,m}\) denotes the ambient corner quadratic form with the same BFSS differential expression and positive scalar regulator, as in the preceding corner comparisons; it is not restricted to the singlet subspace. The output \(H_{M,m}\) is the prescribed singlet restriction. This notation changes neither coupling nor any term of the Hamiltonian. Assume

\[
\begin{aligned}
\rho&=\mathbf1_{\{R_A^2\le Kn\}}
\mathbf1_{\{C_2^{SU(n)}\le32nq^2\}}\rho
\mathbf1_{\{C_2^{SU(n)}\le32nq^2\}}
\mathbf1_{\{R_A^2\le Kn\}},\\
\operatorname{Tr}\rho H_{n,m}&\le E_0n^2.
\end{aligned}
\tag{2}
\]

Here \(R_A^2=\sum_I\operatorname{Tr}A_I^2\), and the Casimir uses the trace normalization \(C_{\rm ad}=2n\). The original corner coordinates are traceless. Write \(p_\lambda\) for its charge probabilities, and \(d_\lambda=\dim V_\lambda\).

For \(0<\kappa,\delta,\eta<1/2\) and \(\Lambda\ge1\), define

\[
p_{\kappa,\delta}=\frac{1+\delta}{(1-\kappa)^2},
\qquad
k_{\kappa,\delta,\eta}=p_{\kappa,\delta}(1+\eta),
\qquad
\mathcal C_{\kappa,\delta,\eta}
=\kappa^{-2}
+p_{\kappa,\delta}(2+\eta^{-1})
+1+\frac{1+\delta^{-1}}{(1-\kappa)^2}.
\tag{3}
\]

There is a physical density matrix \(\sigma\) in the full rank-\(M\) singlet Hilbert space such that

\[
\boxed{\quad
S(\sigma)\ge
S(\rho)-\sum_\lambda p_\lambda\log d_\lambda
-\log(256n/q),
\quad}
\tag{4}
\]

and

\[
\boxed{\quad
\begin{aligned}
\operatorname{Tr}\sigma H_{M,m}
\le{}&\operatorname{Tr}\rho H_{n,m}
+(k_{\kappa,\delta,\eta}-1)
\operatorname{Tr}\rho T_n\\
&+C_{A_0}\mathcal C_{\kappa,\delta,\eta}
\frac{n^2}{\Lambda^2}
+C_{m,K,E_0}\Lambda^4nq.
\end{aligned}
\quad}
\tag{5}
\]

The constants are independent of \(n,q,\rho,\Lambda,\kappa,\delta,\eta\). Fixed constants in the bounded spectator-expander construction are included in them. The construction applies whenever such a fixed bounded positive-gap spectator is chosen; the reviewed existence result supplies it at every sufficiently large \(q\), and the finitely many smaller \(q\ge2\) can be fixed individually. For \(q=1\), the spectator traceless algebra is absent and its gap condition is vacuous.

The positive corner terms are bounded using the actual fermion norm on the support:

\[
\|F_n(A)\|\le24\sqrt K\,n^2,
\qquad
\operatorname{Tr}\rho(T_n+V_n+\mathsf M_{n,m})
\le(E_0+24\sqrt K)n^2.
\tag{6}
\]

In particular (5) has a kinetic coefficient that can approach one without changing the common trial state used in its other terms.

## Spectator localization

Fix a bounded traceless spectator tuple with scalar joint commutant and a positive adjoint gap \(g_0\) on traceless matrices. Both its operator-norm bound and \(g_0\) are independent of rank. The translated-expander theorem gives at most \(J\le256n/q\) scalar translations and invariant Lipschitz corner cutoffs \(\chi_j\) with \(\sum_j\chi_j^2=1\). Choose a guaranteed numerical constant \(0<c_0\le g_0\), decreasing the rectangular lower-bound constant if necessary. On the support of every nonzero branch, use the conservative fixed bounds

\[
c=c_0\Lambda^2q/n,
\qquad
g=g_0\Lambda^2,
\qquad
h:=\min(c,g)=c_0\Lambda^2q/n.
\tag{7}
\]

The actual rectangular and spectator inertia operators are bounded below by \(cI\) and \(gI\), respectively. The values in (7) are the chosen bounds, not the actual least eigenvalues. In particular a larger actual gap does not enlarge the chosen tube radius. The positive spectator adjoint gap and the rectangular corner-spectator gap are both required for the regular base and its normal dimension. There is no inference of the former from the latter.

Write \(p_j=\operatorname{Tr}(\chi_j\rho\chi_j)\) and \(\rho_j=\chi_j\rho\chi_j/p_j\), omitting zero weights. These branches retain the radial and charge cutoffs. Their averaged localization estimates are

\[
\begin{aligned}
\sum_jp_jS(\rho_j)&\ge S(\rho)-\log J,\\
\sum_jp_j\operatorname{Tr}(T_n\rho_j)
&\le\operatorname{Tr}(T_n\rho)
+\frac{C n}{\Lambda^2q^2},\\
\sum_jp_j\operatorname{Tr}(B(A)\rho_j)
&=\operatorname{Tr}(B(A)\rho)
\end{aligned}
\tag{8}
\]

for every corner multiplication observable \(B\), including the complete corner Yukawa operator. The last identity also holds for every function of the corner Casimir. The kinetic coefficient in (8) is the rank-\(n\) coefficient; using the rank-\(M\) coefficient only improves it. No uniform energy bound on each separately normalized \(\rho_j\) is needed: all subsequent branch bounds are averaged before (6) is invoked.

## Same normal state

For each \(\rho_j\), pair its maximally mixed charge factor with one conjugate screen carrier. The resulting corner-plus-abstract-screen state \(\rho_{j,\rm pair}\) has exactly the corner marginal \(\rho_j\), and

\[
S(\rho_{j,\rm pair})
=S(\rho_j)-\sum_\lambda p_{\lambda|j}\log d_\lambda.
\tag{9}
\]

The screen uses the eight actual complex cross-normal bosonic directions and the actual cross fermions. Its bosonic degree is at most \(L_*=64q^2\). Its retained \(U(n)\times U(1)\) equivariance is the one required by the fixed-spectator associated bundle. The spectator and relative fermion modes are present and can initially be put in their invariant vacuum.

Take the full normal radius \(a=\kappa\sqrt h/24\), with the lower bound in (7) fixed uniformly on the branch, and the common physical Gaussian precision from the cutoff source. It occupies all
\(16nq+8(q^2-1)+9\) real normal coordinates. There is one full normal cutoff
\(\vartheta(\max_I\|Y_I^{\rm full}\|_{\rm op}/a)\).
For each common right flavor rotation \(u\in U(8q)\), use its own whole-screen Gram matrix:

\[
G_{j,u}(A)=J_{j,u}(A)^*\chi_A^2J_{j,u}(A),
\qquad
I_{j,u}(A)=\chi_AJ_{j,u}(A)G_{j,u}(A)^{-1/2},
\qquad
(1-e^{-2n})I\le G_{j,u}\le I.
\tag{10}
\]

Every branch in (10) is a pointwise isometry and is separately residual-equivariant. The finite space on which \(G_{j,u}\) acts contains only the abstract screen bosons and cross fermions. The original corner fermion index is an external factor on which the map is the identity. In particular, despite possible mixing of screen charge labels by \(G_{j,u}^{-1/2}\),

\[
(1_{\mathcal F_n}\otimes I_{j,u}(A))^*
(F_n(A)\otimes I)
(1_{\mathcal F_n}\otimes I_{j,u}(A))
=F_n(A)\otimes I_E.
\tag{11}
\]

The same identity holds for every corner multiplication observable. This is stronger than preservation of a scalar position density and is the reason the original corner Yukawa expectation has coefficient one in the final comparison.

Apply the exact fixed-spectator tube half-density and equivariant orbit map to these normal sections. Both positive gaps in (7) and the chosen radius put their support strictly inside the injective tube. The map includes the base determinant and the normal Jacobian and is an exact Hilbert-space isometry into the full \(SU(M)\)-singlet space. Mix the resulting physical states over \(u\), and then over \(j\). These labels are channel variables, not additional physical coordinates or fermions. Separate branch isometries, entropy concavity, (8), and (9) prove (4).

## Complete energy

On precisely the state (10), the reviewed corner derivative gives its leading allowance \(C C_\lambda/(qc)\). The noncommuting Gram derivative and the difference \(G_{j,u}^{-1/2}-I\) contribute only exponentially small terms times polynomials in rank. The same common Gaussian kills the normal-connection derivative of the vacuum, while the complete fermionic orbit generator has the operator bound

\[
\sum_{t\in AB}\rho_F(t)^2\le576qM^2 I,
\qquad
\sum_{t\in\mathfrak{su}(q)}\rho_F(t)^2\le288qM^2 I.
\tag{12}
\]

Thus no omitted fermion sector or unestimated orbital charge remains. The orbit proof retains the exact drift \(-d_Yu[P_N[K,Y]]\), including all cross, spectator, and relative normal components. The scalar geometric terms are controlled by
\(\mathcal R\le2nq/c+(q^2-1)/g\).

Combining the four reviewed kinetic pieces gives, after averaging the localized branches,

\[
\operatorname{Tr}\sigma T_M
\le k_{\kappa,\delta,\eta}\operatorname{Tr}\rho T_n
+C_{A_0}\mathcal C_{\kappa,\delta,\eta}
\frac{n^2}{\Lambda^2}.
\tag{13}
\]

The favorable factor \(n/M\) on the original corner kinetic term has been discarded in this upper bound. The localization error in (8) is included in its displayed allowance. The factors in (3) respectively account for vertical localization, the corner Young inequality and orbit/base terms, and the vertical and horizontal normal Jacobian. All exponentially small Gram terms are bounded by the same allowance uniformly in rank; no change of trial state is made between these estimates.

For the multiplication part \(\mathcal U_N=V_N+\mathsf M_{N,m}+F_N\), apply the deterministic block bounds before averaging the branches. The exact corner marginal identities (8) and (11), together with (6), give

\[
\operatorname{Tr}\sigma\mathcal U_M
\le\operatorname{Tr}\rho\mathcal U_n
+C_{m,K,E_0}\Lambda^4nq.
\tag{14}
\]

This includes the spectator classical tuple and translation, every normal block, the cross and spectator quartics, the regulator mass, and the complete Yukawa operator. Adding (13) and (14) proves (5).

All maps first act on compact smooth equivariant sections on the localized positive-gap regions. The localization cutoffs have the Dirichlet approximation property, the full normal cutoff has zero trace, and the reviewed weak derivative and half-density estimates extend the construction to the input Hamiltonian form domain. The output therefore is an actual finite-energy density matrix, not only a normalized formal section. Its entropy is finite by the positive-mass oscillator comparison, so the entropy-concavity uses above are within the finite-entropy regime.

## Asymptotic consequence

The charge coordinates are integral and zero-sum. Their positive and negative total weight is \(\ell_\lambda\), and the representation is contained in the corresponding \(2\ell_\lambda\) fundamental/antifundamental tensor factors. Since \(n\ell_\lambda\le C_\lambda\),

\[
\log d_\lambda\le2\ell_\lambda\log n
\le64q^2\log n
\le64A_0n\log n.
\tag{15}
\]

Consequently the entropy loss in (4) is \(O_{A_0}(n\log n)=o(n^2)\). One may choose parameters slowly with rank; a concrete choice for all sufficiently large \(n\) is

\[
\Lambda=n^{1/16},
\qquad
\kappa=\delta=\eta=\frac14n^{-1/32}.
\tag{16}
\]

Then \(k_{\kappa,\delta,\eta}-1=O(n^{-1/32})\),
\(\mathcal C_{\kappa,\delta,\eta}/\Lambda^2=O(n^{-1/16})\), and
\(\Lambda^4q/n=O_{A_0}(n^{-1/4})\).
Equations (5)–(6) yield

\[
\operatorname{Tr}\sigma H_{n+q,m}
\le\operatorname{Tr}\rho H_{n,m}
+O_{A_0,m,K,E_0}(n^{2-1/32}),
\qquad
S(\sigma)\ge S(\rho)-O_{A_0}(n\log n).
\tag{17}
\]

The constants and input hypotheses remain those already stated. No commutation of limiting parameters or passage through an uncontrolled family of states is required for this explicit choice.

This is a mesoscopic charged recovery theorem. Actual Gibbs corners still require the separately proved charge conditioning and radial localization before (2) holds. The condition \(q^2/n\le A_0\) excludes recovery at fixed positive \(q/n\). An \(o(n)\)-rank extension alone does not establish convergence of the normalized rank pressure, the mass-removal limit, the low-temperature power, or the requested coefficient.
