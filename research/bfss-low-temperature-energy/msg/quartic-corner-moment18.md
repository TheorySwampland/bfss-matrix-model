# Quartic corner moment

Status: the original full-singlet Gibbs state satisfies \(\langle V^2\rangle=O_{m,I}(N^4)\), \(\langle R^8\rangle=O_{m,I}(N^4)\), and, more generally, \(\langle R^{2p}V^q\rangle=O_{p,q,m,I}(N^{p+2q})\) for every fixed pair of nonnegative integers. The proof uses radial cutoffs and scalar IMS identities on energy eigenvectors. It does not square a form inequality and does not assume that a potential level cutoff has globally bounded gradient.

The [entry](../ENTRY.md), [problem](../input/problem.md), [corner variance task](quartic-corner-variance-task18.md), and [corner coupling flow](../work/corner-coupling-flow.md) were read in full. The required starting estimates were independently established in the [force check](quartic-force-check18.md) and appear in the canonical [potential instrument](../work/quartic-potential-instrument.md). This new note strengthens the available original-state moments; it makes no change to the completed instrument's scope and proves no potential-pin separation or Haar-variance target.

## Setting

Fix \(m>0\), \(N\ge2\), and \(\beta\in I=[a,b]\Subset(0,\infty)\). Write

\[
H=H_{N,m}=T+V+F+M,
\quad T=-\frac\Delta{2N},
\quad M=\frac{Nm^2}{2}R^2,
\quad C_N=\frac{32(N^2-1)}{m^2}.
\tag{1}
\]

The physical form bounds are

\[
H\ge M\ge0,
\qquad H\ge T+V+\frac12M-C_N,
\qquad
\|\nabla V\|^2\le16NR^2V.
\tag{2}
\]

At fixed positive mass the physical form domain is the singlet part of \(H^1\cap D(V^{1/2})\cap D(R)\), with equivalent shifted form norms. A bounded gauge-invariant globally Lipschitz scalar multiplier preserves it. Let \(\psi\) be a normalized physical eigenvector with \(H\psi=E\psi\). The unweighted initial bounds are

\[
\langle R^2\rangle_\psi\le\frac{2E}{Nm^2},
\qquad \langle V\rangle_\psi\le E+C_N.
\tag{3}
\]

The positive-mass operator has compact resolvent, so subsequent Gibbs averaging may use a complete physical eigenbasis.

## Radial cutoff lemma

**Lemma.** Suppose \(f\) is a real gauge-invariant locally Lipschitz function and

\[
\langle f^2\rangle_\psi<\infty,
\qquad
\langle|\nabla f|^2\rangle_\psi<\infty.
\tag{4}
\]

Then \(f\psi\in\mathcal Q(H)\), and

\[
q_H[f\psi]
=E\langle f^2\rangle_\psi
+\frac1{2N}\langle|\nabla f|^2\rangle_\psi.
\tag{5}
\]

**Proof.** Choose a smooth scalar cutoff \(\chi\) with \(0\le\chi\le1\), equal to one on \([0,1]\), zero on \([2,\infty)\), and \(|\chi'|\le c\). Put \(\chi_L(X)=\chi(R(X)/L)\) and \(f_L=\chi_Lf\). Local Lipschitz regularity makes each compactly supported \(f_L\) a bounded globally Lipschitz multiplier. Its Lipschitz constant may depend on \(L,N,f\); uniform boundedness is not required. Gauge invariance ensures that the multiplier remains on the prescribed physical space.

Both \(f_L\psi\) and \(f_L^2\psi\) lie in the original form domain. The weak eigenvalue equation and kinetic product rule give

\[
q_H[f_L\psi]
=E\|f_L\psi\|^2
+\frac1{2N}\int|\nabla f_L|^2|\psi|^2.
\tag{6}
\]

No derivative of a matrix potential occurs, since every potential commutes with the scalar multiplier. Equation (4) gives \(f_L\psi\to f\psi\) in \(L^2\). Also

\[
\nabla f_L=\chi_L\nabla f+f\nabla\chi_L,
\qquad
\|f\nabla\chi_L\|_{L^2(|\psi|^2)}
\le\frac cL\|f\|_{L^2(|\psi|^2)}\longrightarrow0.
\]

Dominated convergence handles the first gradient term, so \(\nabla f_L\to\nabla f\) in \(L^2(|\psi|^2)\). Apply (6) also to \(f_L-f_K\). Its right side tends to zero. Since \(H\ge0\), the vectors are Cauchy in the norm \((q_H[u]+\|u\|^2)^{1/2}\). Closedness identifies the limit as \(f\psi\), and passage to the limit proves (5). This argument uses only the two weighted integrabilities in (4); it does not require globally bounded \(\nabla f\). ∎

## Potential square

The function \(\sqrt V\) is locally Lipschitz because

\[
\sqrt V=\frac{\sqrt N}{2}
\left\|([X_I,X_J])_{I,J}\right\|_{\rm HS}
\]

is the norm of a quadratic polynomial map. Wherever \(V>0\), equation (2) gives

\[
|\nabla\sqrt V|^2
=\frac{\|\nabla V\|^2}{4V}\le4NR^2.
\tag{7}
\]

At differentiability points with \(V=0\), the nonnegative locally Lipschitz function \(\sqrt V\) is at a minimum and has zero gradient. Thus (7) holds almost everywhere, with no division at a zero required. Equation (3) supplies both weighted integrabilities (4). The lemma therefore proves

\[
\sqrt V\,\psi\in\mathcal Q(H),
\qquad
q_H[\sqrt V\,\psi]
=E\langle V\rangle_\psi
+\frac1{2N}\langle|\nabla\sqrt V|^2\rangle_\psi
\le E\langle V\rangle_\psi+2\langle R^2\rangle_\psi.
\tag{8}
\]

This is a safe radial truncation of the proposed square-root multiplier. A level cutoff alone would not justify bounded-gradient multiplication, because bounded \(V\) does not bound \(R\).

Apply the retained-quartic inequality in (2) to the now justified vector \(\sqrt V\,\psi\). It gives

\[
\begin{aligned}
\langle V^2\rangle_\psi
+\frac{Nm^2}{4}\langle R^2V\rangle_\psi
&\le(E+C_N)\langle V\rangle_\psi+2\langle R^2\rangle_\psi,\\
\langle V^2\rangle_\psi
&\le(E+C_N)^2+\frac{4E}{Nm^2}.
\end{aligned}
\tag{9}
\]

The omitted kinetic term in the first line is nonnegative. The second line uses only (3). Gibbs averaging gives the explicit original-state bound

\[
\boxed{
\langle V^2\rangle_\rho
\le\langle H^2\rangle_\rho
+2C_N\langle H\rangle_\rho+C_N^2
+\frac{4\langle H\rangle_\rho}{Nm^2}
=O_{m,I}(N^4).}
\tag{10}
\]

This conclusion was derived for energy eigenvectors and then averaged. It is not a claim that \(V^2\le(H+C_N)^2+4H/(Nm^2)\) holds as an operator or form inequality on arbitrary vectors.

## Spectral moment

The same enlarged inverse-temperature band \([a/2,b]\) used in the force proof controls every fixed spectral moment. Put

\[
A_\beta=\log Z(\beta/2)-\log Z(\beta)\ge0,
\qquad A_\beta\le a_*N^2.
\]

The exact [fixed-mass pressure bound](../work/pressure-limit.md#bound-at-fixed-mass) supplies finite \(a_*\), and \(\Pr_\rho(H>u)\le\min(1,e^{A_\beta-\beta u/2})\). For every positive integer \(r\), integration at \(u=2A_\beta/\beta\) gives

\[
\boxed{
\langle H^r\rangle_\rho
\le r!\left(\frac2\beta\right)^r
\sum_{j=0}^r\frac{A_\beta^j}{j!}
=O_{r,m,I}(N^{2r}).}
\tag{11}
\]

Indeed the lower part of \(r\int_0^\infty u^{r-1}\Pr(H>u)\,du\) contributes \((2A_\beta/\beta)^r\), and the exponential tail contributes the remaining truncated-exponential polynomial. For \(r=4\), the polynomial is \(A_\beta^4+4A_\beta^3+12A_\beta^2+24A_\beta+24\), multiplied by \(16/\beta^4\). No successive halving of \(\beta\) is needed as \(r\) increases.

## Radial eighth moment

Let \(M_p=\langle R^{2p}\rangle_\psi\), with \(M_0=1\). If \(M_p,M_{p-1}\) are finite, the lemma applies to \(f=R^p\), since \(|\nabla R^p|^2=p^2R^{2p-2}\). The stronger physical bound \(H\ge M\) then gives

\[
M_{p+1}\le a_E M_p+p^2b_N M_{p-1},
\qquad
a_E=\frac{2E}{Nm^2},
\qquad b_N=\frac1{N^2m^2}.
\tag{12}
\]

The initial bound is \(M_1\le a_E\). This proves finiteness inductively, with no radial moment assumed beyond the preceding two. In particular

\[
M_2\le a_E^2+b_N,
\quad M_3\le a_E^3+5a_Eb_N,
\quad M_4\le a_E^4+14a_E^2b_N+9b_N^2.
\tag{13}
\]

Thus the explicit eighth-moment consequence is

\[
\boxed{
\langle R^8\rangle_\rho
\le\frac{16\langle H^4\rangle_\rho}{N^4m^8}
+\frac{56\langle H^2\rangle_\rho}{N^4m^6}
+\frac9{N^4m^4}
=O_{m,I}(N^4).}
\tag{14}
\]

Applying the retained-quartic bound to the same \(R^p\psi\) also gives

\[
\langle R^{2p}V\rangle_\psi
\le(E+C_N)M_p+\frac{p^2}{2N}M_{p-1}.
\tag{15}
\]

For example, \(\langle R^4V\rangle_\rho=O_{m,I}(N^4)\). This uses the spectral third moment through the product \(E M_2\), rather than an unjustified bound on an arbitrary state's product of energy and radius.

## Mixed hierarchy

The same proof gives all fixed mixed moments with their natural rank upper exponents. Define

\[
M_{p,q}=\langle R^{2p}V^q\rangle_\psi,
\qquad p,q\in\mathbb Z_{\ge0}.
\]

For \(f=R^pV^{q/2}\), quartic homogeneity \(X\cdot\nabla V=4V\) gives, away from the zero sets and hence almost everywhere by local Lipschitz regularity,

\[
\begin{aligned}
|\nabla f|^2
&=p(p+4q)R^{2p-2}V^q
+\frac{q^2}{4}R^{2p}V^{q-2}\|\nabla V\|^2\\
&\le p(p+4q)R^{2p-2}V^q
+4q^2N R^{2p+2}V^{q-1}.
\end{aligned}
\tag{16}
\]

The first equality is interpreted on \(R>0,V>0\). In the final inequality and the subsequent recurrence, every zero-coefficient term is omitted, so no negative power is needed there when \(p=0\) or \(q=0\). Define

\[
D_{p,q}=\frac{p(p+4q)}{2N}M_{p-1,q}
+2q^2M_{p+1,q-1}.
\tag{17}
\]

Whenever all moments of total index at most \(p+q\) have been proved finite, both the multiplier norm and its gradient norm in the lemma are finite: the indices in (17) are \(p+q-1\) and \(p+q\). The lemma and the two lower bounds in (2) therefore yield

\[
\begin{aligned}
M_{p,q+1}+\frac{Nm^2}{4}M_{p+1,q}
&\le(E+C_N)M_{p,q}+D_{p,q},\\
M_{p+1,q}
&\le\frac2{Nm^2}(E M_{p,q}+D_{p,q}).
\end{aligned}
\tag{18}
\]

Starting with total index zero, these inequalities establish the entire next index layer. Thus the induction includes every form-domain justification and is noncircular.

For a uniform explicit envelope, put \(S_E=E+C_N+1\) and define constants depending only on the moment order and mass by

\[
B_0=1,
\qquad
B_{r+1}=\max\{1,2/m^2\}(1+2r^2)B_r.
\tag{19}
\]

Induction in (18) gives

\[
M_{p,q}\le B_{p+q}N^{-p}S_E^{p+q}.
\tag{20}
\]

For the induction step use \(E\le S_E\), \(E+C_N\le S_E\), \(S_E\ge1\), and \(B_{r-1}\le B_r\). The two derivative coefficients are bounded by

\[
\frac{p(p+4q)}2+2q^2
=\frac{(p+2q)^2}{2}\le2(p+q)^2.
\]

The second derivative-moment term also has a favorable additional factor \(1/(NS_E)\), which may be discarded for (19). Formula (11), together with \(C_N=O_m(N^2)\), now proves

\[
\boxed{
\langle R^{2p}V^q\rangle_\rho
=O_{p,q,m,I}(N^{p+2q})
\quad\text{for every fixed }p,q\ge0.}
\tag{21}
\]

These are rank upper bounds, not claims of matching lower bounds or optimality for the actual Gibbs family. They also imply weighted force bounds \(\langle R^{2p}\|\nabla V\|^2\rangle=O(N^{p+4})\) by (2).

## Consequence for the variance task

For the nonnegative quartic \(W_N\) from [corner coupling flow](../work/corner-coupling-flow.md#closed-interaction), with \(N\ge3\),

\[
0\le W_N=\frac{N^2G_N-4V_N}{2(N^2-4)}
\le\frac{N^2}{2(N^2-4)}R^4
\le\frac9{10}R^4.
\tag{22}
\]

Here \(0\le G_N=R^4-\sum_{I,J}(\operatorname{Tr}X_IX_J)^2\le R^4\). Consequently \(\langle W_N^2\rangle=O(N^4)\) and \(\langle V_NW_N\rangle=O(N^4)\), using (14) and (15).

For the Hermitian response matrix appearing in the companion variance calculation,

\[
K=\frac12\sum_I\{X_I,\nabla_I V\},
\]

Hilbert–Schmidt Cauchy–Schwarz gives

\[
\operatorname{Tr}K^2
\le R^2\|\nabla V\|^2
\le16N R^4V,
\qquad
\langle\operatorname{Tr}K^2\rangle_\rho=O_{m,I}(N^5).
\tag{23}
\]

Thus the new mixed hierarchy validates this coarse response estimate but does not improve it to \(O(N^4)\). The eighth-radius result is available to control a remainder whose Haar \(L^2\) norm is bounded by a constant times \(R^4/N\), if that structural bound is proved separately. Neither such a structural bound nor the desired \(O_k(N^2)\) original-Gibbs Haar variance follows from (21) alone.

## Actual label consequence

As a consequence, rather than an input, the width-\(w=N^{5/4}\) actual potential pointer now has a second label moment. Conditional on \(V\), its label is \(s=\operatorname{round}(V/w+G)\), with standard Gaussian \(G\), so

\[
\mathbb E s^2
\le\frac{3\langle V^2\rangle_\rho}{w^2}+\frac{15}{4}
=O_{m,I}(N^{3/2}),
\qquad \mathbb E v_s^2=O_{m,I}(N^4).
\tag{24}
\]

All three forgotten commuting channels preserve the nonnegative scalar multiplication observable \(V^2\). Hence the complete actual branch law obeys \(\sum p_\xi\langle V^2\rangle_\xi=\langle V^2\rangle_\rho=O(N^4)\). This supplies a stronger moment than the earlier first-moment-only instrument proof required, without changing that proof retrospectively.

The canonical translated references also acquire an averaged raw potential-square bound from their already proved centered pin moment. On their fixed \(O(N^{-1})\) source band,

\[
\sum p_\xi\langle V^2\rangle_{\Gamma_\xi(z)}
\le\frac{2w^2}{\kappa_V}P_{b,N}
+2\sum p_\xi v_s(h)^2
=O_{m,I}(N^4),
\tag{25}
\]

because \(P_{b,N}=O(\sqrt N)\), \(v_s(h)=v_s-hw^2/(2\kappa_V)\), and the additional squared center shift is \(O(N^3)\). This does not imply a corner pin transport or factorization and is not needed for the previous countable first-derivative argument.

## Independent check

A separate reviewer independently derived the radial cutoff lemma, the exact eigenstate potential-square bound (9), the mixed gradient coefficient \(p(p+4q)\), the noncircular total-index recursion, the constants (19), and the spectral-moment polynomial (11). That reviewer obtained a further independent check of the higher-moment induction, then read this complete note and passed all twenty-five numbered equations, including the eighth-radius constants, response-matrix bound, and actual/reference label consequences. The only wording refinement clarified the positive-set interpretation of the first equality in (16); it was incorporated without changing any display. No hidden global gradient bound or operator-square inference was found. All estimates are at fixed positive mass and compact positive inverse temperature; no control as \(m\downarrow0\) is asserted.
