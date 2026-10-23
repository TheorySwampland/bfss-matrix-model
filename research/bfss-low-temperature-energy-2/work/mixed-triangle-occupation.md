# Mixed triangle occupation

Status: a positive operator-form bound for a triangle containing both fast creation and fast annihilation operators. It controls the mixed part of the three-fast/one-slow angular current by the square root of fast occupation density, in the actual Gibbs state and without fast–slow factorization. It does not assert that this occupation density is small.

The [entry](../ENTRY.md) was read in full. The input is the fermionic Gram inequality from [cubic primitive direction](cubic-primitive-direction.md). The result complements the pure-creation primitive: the coherent vacuum-to-three-excitation channel requires a different argument, while every mixed triangle annihilates the fast vacuum. No forum or partner unit was used.

## Mixed CAR square

Let \(A_{ab},B_{bc},C_{ac}\) be three disjoint complex CAR families, with color dimensions \(p,q,r\ge1\), and put \(M=p+q+r\). Define

\[
\mathfrak q^\dagger
=\sum_{a=1}^p\sum_{b=1}^q\sum_{c=1}^r
A_{ab}^\dagger B_{bc}^\dagger C_{ac},
\qquad
\mathfrak q=(\mathfrak q^\dagger)^\dagger,
\qquad Q=\mathfrak q+\mathfrak q^\dagger.
\tag{1}
\]

Write \(N_A,N_B,N_C\) for the three number operators and
\(\mathsf n=N_A+N_B+N_C\). Then

\[
\boxed{
Q^2=\{\mathfrak q,\mathfrak q^\dagger\}
\le(M-2)N_A+(r-1)N_B+qN_C
\le(M-2)\mathsf n.
}
\tag{2}
\]

The equality uses \(\mathfrak q^2=(\mathfrak q^\dagger)^2=0\): all the factors in the odd polynomial \(\mathfrak q^\dagger\) belong to a mutually anticommuting set consisting of \(A^\dagger,B^\dagger,C\). In particular \(Q\) annihilates the joint fast vacuum.

Here is an explicit proof of the inequality. For a rectangular CAR family \(X\), use

\[
(E_X^L)_{ij}=\sum_\alpha X_{i\alpha}^\dagger X_{j\alpha},
\qquad
(E_X^R)_{\alpha\beta}=\sum_iX_{i\alpha}^\dagger X_{i\beta}.
\]

The Gram inequalities on an \(m\times n\) family are

\[
0\le E_X^L\le(m+n-1)I,
\qquad
(E_X^L)^{\mathsf T}\ge-(m-1)I,
\tag{3}
\]

and the analogous column formulas. These are matrix inequalities on the corresponding coordinate-index space tensored with the original fermion module.

Normal ordering (1), or particle-hole conjugating the \(C\) family in the pure cubic square, gives

\[
Q^2=qN_C+W_{AB}-K_{AC}-K_{BC},
\tag{4}
\]

where

\[
\begin{aligned}
W_{AB}
&=\sum_{a,b,b'}A_{ab}^\dagger(E_B^L)_{bb'}A_{ab'},\\
K_{AC}
&=\sum_{b,a,a'}A_{ab}^\dagger(E_C^L)_{a'a}A_{a'b},\\
K_{BC}
&=\sum_{b,c,c'}B_{bc}^\dagger(E_C^R)_{c'c}B_{bc'}.
\end{aligned}
\tag{5}
\]

The \(B\) Gram matrix in \(W_{AB}\) has \(q\) rows and \(r\) flavors, so
\(W_{AB}\le(q+r-1)N_A\).
The transpose bounds give
\(K_{AC}\ge-(p-1)N_A\) and
\(K_{BC}\ge-(r-1)N_B\).
Substituting these inequalities into (4) proves the first bound in (2). Finally \(q\le M-2\) and \(r-1\le M-2\).

The other mixed patterns follow by permuting the three color vertices and, if needed, taking the adjoint. Thus (2) applies to every pattern with one or two fast creators. It does not apply to the all-creation or all-annihilation pattern.

## Number-preserving weight

The form bound survives coefficient weights without passing to an operator norm proportional to the number of modes. For example, let

\[
\mathfrak q_w^\dagger
=\sum_{a,b,c}w_{ac}
A_{ab}^\dagger B_{bc}^\dagger C_{ac},
\qquad Q_w=\mathfrak q_w+\mathfrak q_w^\dagger,
\qquad w_*=\sup_{a,c}|w_{ac}|.
\]

Then

\[
\boxed{Q_w^2\le w_*^2(M-2)\mathsf n.}
\tag{6}
\]

For \(w_*>0\), choose independent random phases on the \(C_{ac}\) modes whose averages, with the appropriate annihilator orientation, equal \(w_{ac}/w_*\). Their unitary conjugations preserve every number operator. The resulting unital completely positive average \(\Phi\) satisfies
\(Q_w=w_*\Phi(Q)\) and \(\Phi(\mathsf n)=\mathsf n\).
Kadison's inequality and (2) give

\[
Q_w^2\le w_*^2\Phi(Q^2)
\le w_*^2(M-2)\mathsf n.
\]

Real weights require only random signs. The zero-weight case is immediate.

The same argument applies to a coefficient
\(\alpha_{ab}\beta_{bc}\gamma_{ac}\), by composing phase averages on the three families. The right side of (6) is then multiplied by
\(\|\alpha\|_\infty^2\|\beta\|_\infty^2\|\gamma\|_\infty^2\).
A finite sum of such coefficients is handled by the operator Cauchy–Schwarz inequality; its constant depends on the number of displayed summands, not on any color rank.

## Full-vector polarization

At commuting block centers \(C_i=\sum_pc_p^iP_p\), define, for each cross root,

\[
\mathbf r_{ab}=c_{p(b)}-c_{p(a)},\qquad
\rho_{ab}=|\mathbf r_{ab}|,\qquad
S_{ab}=\Gamma\cdot\widehat{\mathbf r}_{ab},\qquad
\Pi_{ab,\pm}=\frac{1\pm S_{ab}}2.
\tag{7}
\]

These projectors define the canonical full-vector fast annihilators by the corresponding Bogoliubov transformation of the complex root fermions. The total fast excitation number \(\mathsf n_f\) uses these annihilators. No spin frame inside the rank-eight ranges of \(\Pi_\pm\) has to be chosen.

The fermionic three-fast/one-slow contribution to the Hermitian Gauss-reduced angular current is a finite spin sum of cubic fast chains multiplied by
\(\zeta_\beta=v\cdot\psi_\beta^{\rm slow}\).
Expanding its three fast factors in this polarization gives all-creation and all-annihilation terms, together with mixed terms. Let \(\mathcal M_v\) denote the latter, with their Hermitian adjoints and the original angular coefficients retained.

There are no contractions to a single fast fermion in this expansion: every monomial uses one fermion from each of three distinct root planes. The mixed terms therefore have precisely the form treated in (1), multiplied by the slow Majorana.

For block-central polarization, the spin coefficients are constant on each root rectangle. More generally, root-dependent projector entries still cause no color-counting loss for this form estimate. Expanding the finite spin contractions produces sums of products of three edge functions, one for each root. Each projector or polarization-matrix entry has magnitude at most one. These edge products are exactly the weights treated after (6). The original inverse longitudinal gap multiplies one edge function; on a chart with cross longitudinal gaps at least \(g_1>0\), its absolute value is at most \(1/g_1\).

Consequently, for exactly three retained color groups, there is a numerical constant \(C\), depending only on the fixed spin multiplicity and current convention, such that

\[
\boxed{
\mathcal M_v^2
\le C\,\frac{N\|v\|_{\rm HS}^2}{g_1^2}\,
\mathsf n_f.
}
\tag{8}
\]

The bound acts on the full slow–fast fermion module. To see the slow factor explicitly, \(\zeta_\beta\) anticommutes with every fast fermion and satisfies
\(\zeta_\beta^2=\|v\|_{\rm HS}^2/2\).
Thus multiplying a Hermitian or anti-Hermitian cubic quadrature by the appropriate slow Majorana preserves (2) up to this scalar factor. A finite-sum Cauchy–Schwarz inequality then proves (8). It makes no assumption on the slow state or its correlations with the fast sector.

Equation (8) concerns this multiplication-operator part of the Gauss decomposition. When a full-vector vacuum projector depends on all bosonic matrices, projecting the complete differential angular current also differentiates that projector. Such orbital terms are not identified with \(\mathcal M_v\) and are not removed by (8).

## Actual-state consequence

Suppose the chart and polarization are defined gauge equivariantly, and let \(\chi(X)\) be a real scalar multiplier supported there. Set

\[
\Lambda_v(X)=\frac{\|v(X)\|_{\rm HS}}{\sqrt N\,g_1(X)}.
\]

The pointwise positive form (8), followed by Cauchy–Schwarz in any density with the indicated moment, gives

\[
\boxed{
\frac{|\langle\chi\mathcal M_v\rangle|}{N^2}
\le C\sqrt{
\left\langle
\chi^2\Lambda_v^2\,\frac{\mathsf n_f}{N^2}
\right\rangle}.
}
\tag{9}
\]

In particular, (9) holds in the actual original physical Gibbs state. The positive form is integrated against its actual fermion-valued position density; no reset state, conditional factorization, or large global vacuum probability is used.

This supplies an explicit occupation remainder for the mixed full-vector channel. If a separate actual-state estimate proves
\(\langle\chi^2\Lambda_v^2\mathsf n_f/N^2\rangle\le C s^\eta\)
for some \(\eta>0\), then (9), divided by \(s\), is mass integrable. That occupation estimate is an additional input, not a consequence of the CAR inequality.

No many-block sum is silently included in (8) or (9). Extending the estimate to a growing number of retained triples requires control of their overlap and coefficients. The result recorded here is the three-group form bound and its actual-state implication.
