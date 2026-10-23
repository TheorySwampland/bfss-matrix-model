# Free Yukawa thermal nested bound

The full nested term in the fourth Yukawa coefficient has the required rank bound in the actual free singlet ensemble. More precisely, with \(d=N^2-1\),

\[
\boxed{
\langle K\rangle_{N,q}
=\frac{5952}{5}N^2d+O(qN^2d),
\qquad N\ge2,\quad 0\le q\le\frac14,
}
\tag{1}
\]

where the implied constant is independent of both rank and occupation parameter. In particular, \(\sup_{N,q}|\langle K\rangle_{N,q}|/(N^2d)<\infty\) on this interval. Here \(K\) is the full boson–fermion operator, not only its boson-vacuum compression. The proof retains the exact Haar projection and uses the [uniform free holonomy pair moment](free-holonomy-antipodal-moment.md).

The [entry](../ENTRY.md) was read in full. This note extends the [vacuum nested calculation](free-yukawa-nested-commutator.md) and uses the normalization of the [fourth Yukawa coefficient](free-yukawa-fourth-coefficient.md). The deductions have not undergone independent review.

## Reference and operator

Let \(Q\) be boson occupation and \(P\) the simultaneous boson–fermion gauge-singlet projector. Drop the scalar oscillator zero-point factor and write

\[
\langle O\rangle_{N,q}
=\frac{\operatorname{Tr}(Pq^QO)}{\operatorname{Tr}(Pq^Q)},
\qquad
C=\sum_i a_iB_i,
\qquad
D=[C,C^\dagger],
\qquad
K=[C^\dagger,[C,D]].
\tag{2}
\]

The label \(i=(I,a)\) combines nine spatial flavors with \(d\) adjoint colors. At \(q=0\), \(q^Q\) means the boson vacuum projector. Let

\[
K_0=\langle0_{\mathrm B}|K|0_{\mathrm B}\rangle
\tag{3}
\]

be the fermion operator studied in the vacuum nested note, and let \(\omega_{N,q}\) be the fermion marginal of the actual state in (2). The main estimate before using the exact flavor identity is

\[
\boxed{
\left|\langle K\rangle_{N,q}-\omega_{N,q}(K_0)\right|
\le C_{\mathrm{occ}}qN^4.
}
\tag{4}
\]

All polynomial moments used here exist at each fixed \(N\) and \(q<1\). This follows from the finite fermion dimension and the polynomial occupation growth of the operators, dominated by the full oscillator trace. The normal-order identities below therefore hold first on the finite-occupation core and then inside the trace.

## Exact occupation separation

Set \(S=\sum_iB_i^2\), \(R_{ij}=[B_i,B_j]\), and

\[
\begin{aligned}
X_i&=[B_i,S]+\sum_jB_jR_{ij},\\
W_{lkij}&=[B_l,[B_k,R_{ij}]],\\
Z_{li}&=[B_l,X_i]
-\sum_k\left([B_i,R_{kl}]+[B_k,R_{il}]\right)B_k.
\end{aligned}
\tag{5}
\]

Boson normal ordering gives the exact decomposition

\[
\boxed{
K=K_0+\sum_{l,i}a_l^\dagger a_iZ_{li}
+\sum_{l,j,i,k}a_l^\dagger a_j^\dagger a_i a_kW_{lkij},
}
\tag{6}
\]

with

\[
\begin{aligned}
K_0&=-\sum_iX_iB_i\\
&=2S^2-\sum_{i,j}
\left(B_iB_j^2B_i+B_iB_jB_iB_j\right).
\end{aligned}
\tag{7}
\]

Indeed,

\[
D=S+\sum_{i,j}a_j^\dagger a_iR_{ij},
\qquad
[C,D]=\sum_i a_iX_i
+\sum_{i,j,k}a_j^\dagger a_i a_k[B_k,R_{ij}],
\]

and commuting once more with \(C^\dagger\) proves (6). The nested note reduces \(K_0\) to Clifford degree at most four. The coefficients \(Z\) and \(W\) have Clifford degree at most four and two, respectively.

At fixed holonomy, let \(n_{li}=\langle a_l^\dagger a_i\rangle_{\mathrm B,U}\). Bosonic Wick contraction replaces the two occupation terms in (6) by

\[
\sum_{l,i}n_{li}Z_{li}
+\sum_{l,j,i,k}
(n_{li}n_{jk}+n_{lk}n_{ji})W_{lkij}.
\tag{8}
\]

Their subsequent fermion insertion and Haar integral remain essential. Formula (8) alone does not permit a norm replacement of \(n\), because that would lose the color contractions.

## Matrix propagator

Use a Hermitian fundamental color basis normalized by \(\operatorname{tr}(t^at^b)=\delta_{ab}\). For the traceless matrix fields

\[
a_I=\sum_a a_{Ia}t^a,
\qquad
\psi_\alpha=\sum_a\psi_\alpha^at^a,
\]

the Yukawa ladder has the exact single-trace form

\[
\boxed{
C=\sum_{I,\alpha,\beta}
\Gamma^I_{\alpha\beta}
\operatorname{tr}(a_I\psi_\alpha\psi_\beta).
}
\tag{9}
\]

The symmetric color part of the trace vanishes after contracting the symmetric \(\Gamma^I\) with the fermions; its possible CAR scalar is zero because \(\operatorname{tr}\Gamma^I=0\). The antisymmetric color part is \(if^{abc}/2\), reproducing the definition of \(B_{Ia}\). The same formula with \(a_I^\dagger\) gives \(C^\dagger\). There are no rank-dependent vertex coefficients in (9), and \(|\Gamma^I_{\alpha\beta}|\le1\).

Diagonalize \(U\), with eigenangles \(\theta_1,\ldots,\theta_N\). For a function \(f\) of a root phase, the adjoint covariance has the matrix-index form

\[
\mathcal P_f(ij;kl)
=\delta_{il}\delta_{jk}f(\theta_i-\theta_j)
-\frac{f(0)}N\delta_{ij}\delta_{kl}.
\tag{10}
\]

This follows from the off-diagonal matrix units and the neutral traceless diagonal subspace. The second term removes the scalar matrix direction. Reversing the order of a contraction can reverse the sign of its phase argument; all bounds below include both orientations.

Normal order with respect to boson vacuum and the maximally mixed fermion state. The reference contractions are \(\mathcal P_1\) for an allowed vacuum boson pair and \(\mathcal P_{1/2}\) for a same-flavor Majorana pair. The remaining covariance in a normalized holonomy-twisted Wick expectation is the difference between the twisted and reference covariances. Its scalar entries are

\[
\begin{aligned}
\text{boson:}\qquad
\nu_\pm(\delta)
&=\frac{qe^{\pm i\delta}}{1-qe^{\pm i\delta}},
&|\nu_\pm(\delta)|&\le\frac q{1-q},\\
\text{fermion:}\qquad
g_\pm(\delta)-\frac12
&=\frac1{1+e^{\pm i\delta}}-\frac12
=\mp\frac i2\tan\frac\delta2,
&\left|g_\pm(\delta)-\frac12\right|
&\le\frac12\left|\sec\frac\delta2\right|.
\end{aligned}
\tag{11}
\]

In particular, the residual fermion covariance has value zero at \(\delta=0\), so it has no scalar-subtraction term in (10). Keeping the general form (10) for every edge is nevertheless convenient for a common count.

The boson and fermion normalized twisted traces are Gaussian and satisfy Wick's rule away from the fermion-character zero set. This is an algebraic property of their quadratic implementers and does not assert positivity of either insertion functional. Their product is integrated against the exact positive measure

\[
d\mu_{N,q}(U)
=\frac{\det(1+\operatorname{Ad}U)^8
\det(1-q\operatorname{Ad}U)^{-9}}
{\operatorname{Tr}(Pq^Q)}\,dU.
\tag{12}
\]

The character-zero set has measure zero. The uniform integrability established below justifies the resulting normalized insertion integrals across it.

## Connected contraction

Every term of \(K\) can be expanded into connected contractions of four labeled cubic vertices of the form (9). Here connected refers to the graph on those four original vertices, retaining vertices even after all their fields have been contracted.

To see this, use the normal-order product rule relative to the reference covariance above. A product of two normal-ordered polynomials is the sum over their cross-contractions, with a remaining normal-ordered product. Its term with zero cross-contractions is graded commutative. Every Yukawa vertex and every intermediate commutator has even fermion parity, so this zero-contraction term cancels in a commutator.

Start with \([C,C^\dagger]\). Every surviving term has at least one canonical contraction joining the two vertices. In the bracket with the next \(C\), at least one new canonical contraction joins the new vertex to the existing connected graph. The final bracket with \(C^\dagger\) does the same. Thus every surviving term has a connected canonical subgraph on all four vertices, with at least three edges. Remaining twisted Wick contractions add edges and preserve connectivity.

Each original vertex has three half-edges. A complete contraction therefore has

\[
V=4,\qquad E=6.
\tag{13}
\]

There are four fermion edges and two boson edges in total. At least one fermion edge is canonical, because three canonical edges are required and at most two can be bosonic. In particular there are at most three residual fermion factors. The fourth inverse moment used below is a convenient common bound.

This connectedness statement is the cancellation that an absolute estimate of the eight expanded operator words would miss. It is established algebraically before any normalized twisted trace or Haar integration.

## Color count

First choose the crossed term \(\delta_{il}\delta_{jk}\) of (10) for every edge. Each trace vertex has a cyclic color order, and these contractions give a connected oriented ribbon graph. If \(F\) is the number of closed matrix-index loops, Euler's formula gives

\[
F=E-V+2-2h=4-2h\le4,
\tag{14}
\]

where \(h\ge0\) is the genus of its thickening. There are therefore at most \(N^4\) assignments of its free color indices.

Now choose the second term of (10) on \(s\) edges. Each such choice contributes an explicit factor \(N^{-1}\). Replacing a crossed edge by \(\delta_{ij}\delta_{kl}\) changes the number of index loops by at most one: in the permutation description of the ribbon graph, its edge transposition is replaced by the identity, so the face permutation changes by one transposition. If \(F'\) is the resulting number of index loops, then

\[
F'\le F+s,
\qquad
N^{F'}N^{-s}\le N^F\le N^4.
\tag{15}
\]

This argument retains every traceless correction. It does not replace the \(SU(N)\) covariance by an unconstrained \(U(N)\) covariance.

The scalar propagator factors may depend on the assigned face labels, but this does not change the index-loop count. For a fixed assignment, each residual fermion factor in (11) depends on a pair of eigenangles. Equal labels give a bounded value, and distinct labels have the same moment bound by permutation invariance of \(\mu_{N,q}\).

Let

\[
M_4=
\sup_{N\ge2}\sup_{0\le q\le1/4}
\mathbb E_{\mu_{N,q}}
\left|\sec\frac{\theta_1-\theta_2}{2}\right|^4<\infty,
\tag{16}
\]

as proved in the free holonomy note. For any assigned list of \(r\le4\) pairs, Hölder's inequality gives

\[
\mathbb E_{\mu_{N,q}}
\prod_{e=1}^r
\left|\sec\frac{\theta_{u_e}-\theta_{v_e}}2\right|
\le M_4^{r/4}\le M_4.
\tag{17}
\]

Repeated pairs and repeated labels are allowed. No independence assumption is used. The two boson edges have bounded scalar factors, using \(q/(1-q)\le1/3\) for residual contractions and one for canonical contractions. Combining (15) and (17) bounds the actual Haar integral of the absolute value of each connected diagram by a constant times \(M_4N^4\).

There are only finitely many labeled diagrams, with a number independent of rank. For example, an intentionally loose count is

\[
L=8\cdot9^4\cdot16^8\cdot11!!\cdot4^6.
\tag{18}
\]

The factors respectively cover the eight commutator words, spatial and fermion flavor choices, all pairings of twelve labeled field positions, and the canonical-or-residual and crossed-or-traceless choices on six edges. Wick signs have modulus one, and the tracial fermion contractions have modulus at most one. Retaining all these possibilities, including impossible pairings, only enlarges the bound. Thus the full expectation obeys \(|\langle K\rangle_{N,q}|\le LM_4N^4\).

## Occupation gain

The same connected expansion proves (4) with an additional factor \(q\). The contribution with no residual boson edges is precisely the vacuum coefficient \(K_0\), subsequently evaluated in the current fermion marginal \(\omega_{N,q}\). This is also immediate from the exact normal ordering (6).

Every other complete diagram has at least one residual boson edge. Its scalar coefficient is bounded by \(q/(1-q)\), while the other boson edge is bounded uniformly. The traceless part of a residual boson edge has the same factor, since its coefficient is \(\nu_\pm(0)/N\). Hence the preceding count gives, for example,

\[
\left|\langle K\rangle_{N,q}-\omega_{N,q}(K_0)\right|
\le\frac43LM_4qN^4,
\qquad 0\le q\le\frac14.
\tag{19}
\]

The value of this numerical constant is not significant; its independence of rank and occupation parameter is. Equation (19) is a bound on the actual correlated singlet expectation, obtained by integrating absolute values of its explicit scalar contraction terms. No physical boson–fermion factorization is introduced.

Finally, the exact flavor average from the vacuum nested note gives

\[
\omega_{N,q}(K_0)
=\frac{5952}{5}N^2d
-\frac{363}{5}N C(q),
\qquad
C(q)=\langle C_{\mathrm F}\rangle_{N,q}.
\tag{20}
\]

The [free Casimir bound](free-fermion-casimir.md#free-physical-ensemble) is

\[
0\le C(q)\le18Nd\frac q{(1-q)^2}.
\]

Using \(N^4\le\frac43N^2d\) for \(N\ge2\), equations (19)–(20) yield the explicit version of (1),

\[
\boxed{
\left|\langle K\rangle_{N,q}
-\frac{5952}{5}N^2d\right|
\le
\left(\frac{16}{9}LM_4+\frac{104544}{45}\right)qN^2d,
\qquad 0\le q\le\frac14.
}
\tag{21}
\]

The second constant is \((6534/5)(4/3)^2\), from the Casimir term alone. This proves both the full finite-occupation rank bound and its uniform vacuum limit.

## Scope

The [fourth coefficient identity](free-yukawa-fourth-coefficient.md#exact-thermal-identity) is

\[
a_{4,N}(\tau)
=\frac{\tau^2\operatorname{Var}_{N,q}(D)
-\tau\langle K\rangle_{N,q}}{8N^2},
\qquad q=e^{-\tau}.
\]

The present theorem controls its full nested contribution for \(\tau\ge\log4\). It does not by itself bound the remaining variance, prove convergence of any normalized coefficient as \(N\to\infty\), or control the interacting expansion remainder. The proof uses a fixed finite number of propagators and the available inverse moment; it does not assert an all-order connected estimate.
