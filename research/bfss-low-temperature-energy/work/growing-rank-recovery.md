# Growing rank recovery

The same compact full-normal state used in [Mesoscopic normal recovery](mesoscopic-normal-recovery.md) gives a recovery with entropy loss \(o(n^2)\) and energy cost \(o(n^2)\) throughout \(q=o(n^{3/5})\). The proof retains the explicit frequency and occupation factors instead of bounding \(q^2/n\) by a fixed constant. A useful uniform parameter is \(z=(q/n)(1+q^2/n)^2\); the normalized energy allowance is \(O(z^{1/7})\). The result concerns the stated radially supported, charge-truncated input states. It does not supply their actual Gibbs probability or a rank-sequence limit.

The complete [entry](../ENTRY.md), prescribed [problem](../input/problem.md), mesoscopic recovery source, and its four input source–review pairs were read: [full normal cutoff](mesoscopic-screen-cutoff.md), [corner derivative](mesoscopic-corner-derivative.md), [orbit and geometric kinetic estimate](mesoscopic-orbit-kinetic.md), and [multiplication estimate](mesoscopic-screen-potential.md). The geometric density identities and localization were also checked. All twenty-three equations and the complete proof passed [independent review](growing-rank-recovery-review.md).

## Uniform statement

Fix \(m,K,E_0>0\). Let \(n,q\) be integers with \(1\le9q\le n\), and set

\[
M=n+q,\qquad
R=1+\frac{q^2}{n},\qquad
z=\frac qn R^2.
\tag{1}
\]

Let \(\rho\) be an \(SU(n)\)-invariant density matrix on the full ambient corner Hilbert space, including its complete original fermion factor. Assume finite entropy and Hamiltonian form expectation, and

\[
\begin{aligned}
\rho&=P_{n,q}\rho P_{n,q},\qquad
P_{n,q}=\mathbf1_{\{R_A^2\le Kn\}}
\mathbf1_{\{C_2^{SU(n)}\le32nq^2\}},\\
R_A^2&=\sum_I\operatorname{Tr}A_I^2,
\qquad \operatorname{Tr}\rho H_{n,m}\le E_0n^2.
\end{aligned}
\tag{2}
\]

The two projections in \(P_{n,q}\) commute. Here \(H_{n,m}\) in an input expectation denotes the ambient corner quadratic form with the prescribed BFSS differential expression, coupling \(g_n^2=1/n\), and positive scalar regulator. The input need not be a singlet. The output Hamiltonian below is the prescribed physical singlet restriction. Let \(p_\lambda\) be the input charge probabilities and \(d_\lambda=\dim V_\lambda\), with Casimir normalization \(C_{\rm ad}=2n\).

For \(0<\kappa,\delta,\eta<1/2\) and \(\Lambda\ge1\), put

\[
\begin{aligned}
p&=\frac{1+\delta}{(1-\kappa)^2},\qquad
k=p(1+\eta),\\
\mathcal C&=\kappa^{-2}+p(2+\eta^{-1})
+1+\frac{1+\delta^{-1}}{(1-\kappa)^2}.
\end{aligned}
\tag{3}
\]

There is a density matrix \(\sigma\) in the full rank-\(M\) singlet Hilbert space, with finite physical Hamiltonian form expectation and finite entropy, such that

\[
\boxed{\quad
\begin{aligned}
S(\sigma)
&\ge S(\rho)-\sum_\lambda p_\lambda\log d_\lambda
-\log(256n/q),\\
\operatorname{Tr}\sigma H_{M,m}
&\le\operatorname{Tr}\rho H_{n,m}
+(k-1)\operatorname{Tr}\rho T_n
+C R\mathcal C\frac{n^2}{\Lambda^2}
+C_{m,K,E_0}\Lambda^4nq.
\end{aligned}
\quad}
\tag{4}
\]

The constants are independent of \(n,q,\rho,\Lambda,\kappa,\delta,\eta\). They include the fixed constants of a uniformly bounded positive-gap spectator family. The [bounded expander construction](gibbs-expander-separation.md#bounded-physical-tuple) supplies such spectators for all sufficiently large \(q\). Choose the finitely many smaller irreducible spectators once; decreasing the common positive gap and increasing the common norm bound includes them in the same constants. At \(q=1\), the traceless spectator algebra is absent and its adjoint-gap condition is vacuous. There is no fixed bound on \(q^2/n\) in (4).

The original corner fermion bound on the radial support gives

\[
\|F_n(A)\|\le24\sqrt K\,n^2,\qquad
\operatorname{Tr}\rho(T_n+V_n+\mathsf M_{n,m})
\le(E_0+24\sqrt K)n^2.
\tag{5}
\]

Thus the coefficient loss in (4) can be estimated using the original input energy bound.

## Common state and gap

Use the [translated spectator localization](translated-expander-gap.md) and its invariant Lipschitz partition \(\sum_j\chi_j^2=1\), with \(J\le256n/q\). Each nonzero localized branch retains both projections in (2). Choose fixed numerical constants \(0<c_0\le g_0\) below the guaranteed rectangular and spectator gap constants, and use the conservative lower bounds

\[
c=c_0\Lambda^2q/n,\qquad
g=g_0\Lambda^2,\qquad
h=\min(c,g)=c,\qquad
a=\frac{\kappa\sqrt h}{24}.
\tag{6}
\]

These are chosen bounds; they are not the possibly larger actual least eigenvalues. Both gaps are hypotheses of the regular fixed-spectator chart. In particular the fixed radius in (6) satisfies the upper bound needed for the multiplication estimate, as well as lying strictly inside the injective cone. The [reach estimate](fixed-spectator-reach.md) gives \(\|S_Y\|\le\kappa\) on its support.

Pair each localized corner charge with its selected conjugate screen carrier. Take their entire finite direct sum \(E\), containing only screen bosons and physical cross fermions. The original corner fermions are an untouched external factor. The total normal occupation satisfies \(L\le L_*=64q^2\), while the full real normal dimension is

\[
D=16nq+8(q^2-1)+9,\qquad
\frac D2+L_*=8nq+68q^2+\frac12\le16nq.
\tag{7}
\]

The last bound uses only \(9q\le n\), not a bound on \(q^2/n\). Use the single full-normal cutoff and the common physical Gaussian frequency

\[
\omega=\frac{32}{a^2}
\left(\frac{64q^2}{n}\log3+2\log9+4\right)
\le\frac{C R}{a^2}.
\tag{8}
\]

For every localization branch and common right flavor rotation \(u\in U(8q)\), let \(J_u\) be its uncut carrier isometry, and set

\[
\begin{aligned}
\chi_A(Y)&=\vartheta\!\left(\max_I\|Y_I^{\rm full}\|_{\rm op}/a\right),\\
G_u(A)&=J_u(A)^*\chi_A^2J_u(A),\qquad
I_u(A)=\chi_AJ_u(A)G_u(A)^{-1/2},\\
\varepsilon&=e^{-2n},\qquad s_0=1-\varepsilon,
\qquad s_0I\le G_u\le I,
\qquad I_u^*I_u=I.
\end{aligned}
\tag{9}
\]

Here \(0\le\vartheta\le1\), \(\vartheta=1\) on \([0,1/2]\), \(\vartheta=0\) on \([1,\infty)\), and \(|\vartheta'|\le3\) almost everywhere. The last line is the full occupation-band tail theorem, with (8) inserted before taking the tail estimate. Its proof is valid at arbitrary finite \(L_*\); the growing frequency compensates for the factor \(3^{L_*}\). It has no carrier-dimension or charge-count loss. The frequency and radius are constant in \(A\) on each branch. Consequently a growing frequency creates no new corner derivative, and the common Gaussian is still annihilated by every skew normal-coordinate generator.

All subsequent estimates use exactly (9), with its own whole-screen Gram inverse in each flavor branch. The finite matrix may mix charge labels. Pointwise isometry and its identity action on the original corner fermion factor give, for every corner multiplication observable \(B(A)\),

\[
(1_{\mathcal F_n}\otimes I_u(A))^*
(B(A)\otimes1)
(1_{\mathcal F_n}\otimes I_u(A))
=B(A)\otimes1_E.
\tag{10}
\]

This includes the full original corner Yukawa operator. Each branch retains \(U(n)\times U(1)\) equivariance. The exact tube half-density and orbit map therefore give a singlet isometry in each branch; flavor and localization labels are mixed as channel variables, with no additional physical degrees of freedom.

## Vertical and corner cost

The full normal cutoff estimate, before specializing the rank range, gives

\[
T_{\rm normal}
\le\frac{C nqR}{a^2}
\le C\frac{n^2R}{\kappa^2\Lambda^2}.
\tag{11}
\]

All terms in (11) are evaluated after the common Gram normalization. Equation (7) controls the oscillator energy, and the cutoff-gradient error is absorbed using the same tail bound (9).

The leading flavor-averaged corner derivative estimate also needs only \(9q\le n\). The positive and negative bosonic partitions have at most \(4q\) rows, so their Casimirs bound occupation by the factor \(n/9\) throughout that range. Keeping their Casimirs as operators gives the estimate on coherent vectors in the whole \(E\), including external correlations. With \(C_*=32nq^2\), the physical leading allowance is

\[
\frac1{2M}\,C\frac{nC_*}{qc}
\le C\frac{n^2}{\Lambda^2}.
\tag{12}
\]

For completeness, retain the unsimplified error constants from equations (6), (9), and (11) of the [corner derivative source](mesoscopic-corner-derivative.md):

\[
B_*\le C\frac nc q^4,\qquad
B_0\le C\frac{nq}{c},\qquad
B_h\le C\frac{\kappa^2}{a^2}.
\tag{13}
\]

The inverse-Gram derivative is estimated by its noncommutative resolvent integral. Writing \(G_u^{-1/2}=I+(G_u^{-1/2}-I)\) in the carrier derivative keeps the leading Haar estimate on the unnormalized input; its remaining term uses \(B_*\). Since \(s_0\ge1-e^{-18}\) and \(\|G_u^{-1/2}-I\|\le\varepsilon/s_0\), the scalar Gram and cutoff allowance after the physical factor \(1/(2M)\) obeys

\[
\begin{aligned}
\mathcal E_{\rm G}
&\le\frac{C}{\Lambda^2}
\left[(nq^3+n)e^{-4n}+q^{-1}e^{-2n}\right]\\
&\le C\frac{n^2}{\Lambda^2}.
\end{aligned}
\tag{14}
\]

Indeed, \(B_*/M\le Cnq^3/\Lambda^2\), \(B_0/M\le Cn/\Lambda^2\), and \(B_h/M\le C/(\Lambda^2q)\). For \(q\le n\), all remaining polynomial factors in (14) are dominated uniformly by their exponential factors. There is no hidden constant depending on an upper bound for \(q^2/n\). The physical corner form therefore has coefficient \(1+\eta\) on the original rank-\(M\) corner kinetic form and allowance \(C(1+\eta^{-1})n^2/\Lambda^2\).

## Orbit and geometric cost

Use the unspecialized orbit estimate (20) of [Mesoscopic orbit kinetic estimate](mesoscopic-orbit-kinetic.md). Its complete fermion terms have constants \(576qM^2/c\) and \(288qM^2/g\) before the physical kinetic factor, with the second term absent at \(q=1\). They hold on the full physical Fock space, independently of bosonic occupation and all fermion correlations. Its normal angular term keeps \(L(L+M-1)/(Mh)\). With \(L\le64q^2\) and (6),

\[
\begin{aligned}
\mathcal E_{\rm orb}
&\le C\left[
\frac{Mq}{c}+\frac{Mq}{g}
+\frac{q^4+Mq^2}{Mh}+\frac1{Mh}
\right]\\
&\le\frac{C}{\Lambda^2}
\left(n^2+nq+q^3+q^{-1}\right)
\le C\frac{n^2R}{\Lambda^2}.
\end{aligned}
\tag{15}
\]

The last step uses \(q^3\le nq^2\), \(nq\le n^2\), and \(q\ge1\). In particular the larger occupation contributes \(q^3/\Lambda^2\), which is bounded by the occupation factor already present in (11). The angular generators preserve degree at every common Gaussian precision. The orbit derivative also retains the entire projected normal drift, including cross, spectator, and relative coordinates; no new Gram derivative occurs along a fixed-representative orbit curve.

The geometric inputs are independent of the occupation cutoff. Their inverse-inertia trace and localization allowance satisfy

\[
\mathcal R\le\frac{2nq}{c}+\frac{q^2-1}{g}
\le C\frac{n^2}{\Lambda^2},\qquad
W_{\rm loc}\le C\frac{n}{\Lambda^2q^2}.
\tag{16}
\]

The vertical Jacobian, horizontal Jacobian, and base determinant bounds apply on the same support with the same factors \(72\), \(288(1+\delta^{-1})(1-\kappa)^{-2}\), and \(5\) multiplying their respective inverse-inertia traces. The corner and orbit forms together receive the factor \(p\) in (3). Combining (11)–(16), and averaging the localized branches, gives

\[
\operatorname{Tr}\sigma T_M
\le k\operatorname{Tr}\rho T_n
+C R\mathcal C\frac{n^2}{\Lambda^2}.
\tag{17}
\]

The favorable factor \(n/M\) on the original corner kinetic term has been discarded. The localization error fits (17) uniformly: \(k\le9\) in the parameter range, \(R\ge1\), and \(n/q^2\le n^2\). This establishes every kinetic term without using a mesoscopic constant \(C_{A_0}\).

## Multiplication, entropy, and domain

The deterministic multiplication estimate requires only \(q\le n\), the full operator-norm cutoff, and \(a^2\le C\kappa^2\Lambda^2q/n\). Equation (6) supplies precisely that upper bound. The spectator and translation have operator norm \(O(\Lambda)\), and so does the total bottom block after adding the normal coordinate. Apply the pointwise quartic, scalar mass, and complete fermion bounds to each branch, then average before invoking the original energy bound (5). The exact multiplication marginal (10) and localization identity yield

\[
\operatorname{Tr}\sigma(V_M+\mathsf M_{M,m}+F_M)
\le\operatorname{Tr}\rho(V_n+\mathsf M_{n,m}+F_n)
+C_{m,K,E_0}\Lambda^4nq.
\tag{18}
\]

No separately normalized localization branch is assumed to obey \(E_0n^2\). Its positive multiplication expectations are averaged back to those of \(\rho\) first. Adding (17) and (18) proves the energy statement in (4).

The singlet charge pairing has exactly the input corner marginal and loses \(\sum_\lambda p_\lambda\log d_\lambda\) in entropy. Each flavor branch then uses an exact isometry (9), followed by the exact geometric isometry. Concavity and the localization entropy inequality prove the first line of (4). The corner Hilbert space is center neutral, so its charge coordinates are integral and zero-sum. The mixed tensor realization and \(n\ell_\lambda\le C_\lambda\) give

\[
\sum_\lambda p_\lambda\log d_\lambda
\le64q^2\log n,
\qquad
S(\sigma)\ge S(\rho)-64q^2\log n-\log(256n/q).
\tag{19}
\]

The form-domain argument is unchanged at each finite \(n,q\). The frequency (8), degree bound, and all fiber dimensions are finite. Localization supplies Dirichlet approximation on positive-gap base regions. The full normal cutoff has zero trace, and (11)–(17) bound its vertical and horizontal weak derivatives together with both geometric half-densities. The smooth equivariant construction therefore extends by form closure, and by zero extension outside the injective tube, to the actual physical singlet form domain. Finite energy and the positive-mass oscillator comparison imply finite output entropy. No uniform derivative order, uniform Sobolev embedding constant, or dimension of \(E\) is used in this extension.

## Growing range

For \(0<z\le1\), choose explicit parameters

\[
\kappa=\delta=\eta=\frac14z^{1/7},\qquad
\Lambda^2=Rz^{-3/7}.
\tag{20}
\]

They satisfy the theorem's parameter conditions, including \(\Lambda\ge1\). If \(t=z^{1/7}/4\), then \(k=(1+t)^2/(1-t)^2\) and \(\mathcal C\le Ct^{-2}\). Consequently

\[
k-1\le Cz^{1/7},\qquad
\frac{R\mathcal C}{\Lambda^2}\le Cz^{1/7},\qquad
\Lambda^4\frac qn=R^2z^{-6/7}\frac qn=z^{1/7}.
\tag{21}
\]

Using (5) in (4) proves the uniform quantitative recovery

\[
\boxed{\quad
\begin{aligned}
\operatorname{Tr}\sigma H_{n+q,m}
&\le\operatorname{Tr}\rho H_{n,m}
+C_{m,K,E_0}n^2z^{1/7},\\
S(\sigma)&\ge S(\rho)-64q^2\log n-\log(256n/q).
\end{aligned}
\quad}
\tag{22}
\]

The governing parameter is

\[
z=\frac qn+\frac{2q^3}{n^2}+\frac{q^5}{n^3},\qquad
z\longrightarrow0
\quad\Longleftrightarrow\quad q=o(n^{3/5}).
\tag{23}
\]

The implication \(z\to0\Rightarrow q=o(n^{3/5})\) follows from \(q^5/n^3\le z\). Conversely, substituting \(q=o(n^{3/5})\) into all three terms gives \(z\to0\). Along this range, \(9q\le n\) holds eventually and \(q^2\log n=o(n^2)\). Thus (22) has both energy allowance \(o(n^2)\) and entropy loss \(o(n^2)\), uniformly over inputs satisfying (2) with fixed \(m,K,E_0\). The parameters vary only with \(n,q\), and every estimate applies to the single state already constructed at those parameters.

The range (23) is a sufficient consequence of these estimates, not an obstruction theorem at its endpoint. Larger ranges may require sharper estimates. This result does not prove that arbitrary Gibbs corners satisfy (2), does not give a vanishing error at fixed positive \(q/n\), and does not establish any prescribed rank, mass-removal, or low-temperature limit.
