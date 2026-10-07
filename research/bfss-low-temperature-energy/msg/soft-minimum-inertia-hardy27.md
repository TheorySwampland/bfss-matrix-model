# Soft minimum inertia Hardy estimate

A logarithm of an inverse spectral power extends the global inertia Hardy estimate to a growing number of weak color directions. Its gradient bound depends on a weighted inverse eigenvalue, with no factor equal to the number of weak directions. The remaining spectral curvature costs only \(O(k\log N)\). Consequently the same kinetic coefficient and scalar remainder hold on the entire region \(\lambda_{k+1}>g\) for \(k\) of order \(N/\log N\).

The complete [entry](../ENTRY.md), [problem](../input/problem.md), and frozen [low-spectrum Hardy source](global-inertia-hardy27.md) were read. The root proposed the full-spectrum soft minimum and the pair decomposition to avoid the recursive cutoff loss. Lacia derived the precise power, uniform tail estimate, constants, and domain argument below. The same existing focused collaborator independently checked this mechanism and every numerical allowance before the source was written, then read every paragraph and all 22 displays of the completed source; the [sole review](soft-minimum-inertia-hardy-review27.md) records that complete audit. This records shared development without claiming blind discovery.

## Physical statement

Use the original nine traceless Hermitian matrices, trace-orthonormal coordinates, Euclidean measure, and kinetic coefficient. Set

\[
\begin{gathered}
d=N^2-1,\qquad
\mathcal I_X=\sum_{I=1}^9\operatorname{ad}_{X_I}^2,
\qquad
0\le\lambda_1(X)\le\cdots\le\lambda_d(X),\\
p=\lceil4\log(2N)\rceil,\qquad
1\le k<d,\qquad k(p+1)\le N/2,\qquad
\mathcal U_{k+1,g}=\{X:\lambda_{k+1}(X)>g\},\quad g>0,\\
T[f]=\frac1{2N}\int\|\nabla_Xf\|^2\,dX.
\end{gathered}
\tag{1}
\]

All logarithms are natural. The integer condition in (1) is an explicit hypothesis; a positive admissible \(k\) exists for all sufficiently large ranks. For every \(N\ge2\) and \(k\) satisfying it, and every vector-valued \(f\in H_0^1(\mathcal U_{k+1,g})\),

\[
\boxed{
\int_{\mathcal U_{k+1,g}}\frac{\|f(X)\|^2}{\lambda_1(X)}\,dX
\le\frac{16}{81N^2}\int\|\nabla_Xf\|^2\,dX
+\frac{5000}{g}\|f\|^2
=\frac{32}{81N}T[f]+\frac{5000}{g}\|f\|^2.
}
\tag{2}
\]

Both constants are independent of \(k\), \(N\), and \(g\). The coefficient space may contain the entire physical fermion fiber and any finite external representation. There is no normal-tube, matrix-norm, radius, or block-label assumption. The only Dirichlet boundary is that of the indicated actual spectral region.

## Differential input

The established adjoint calculation in [the low-spectrum source, (4)–(15)](global-inertia-hardy27.md#adjoint-identity) gives the following three facts. At a fixed tuple choose an orthonormal Hermitian inertia eigenbasis \(t_a\), and write
\(V_{ab}=\sum_\alpha|\langle t_a,(\partial_\alpha\mathcal I_X)t_b\rangle|^2\).
Then

\[
\begin{gathered}
\Delta_X\mathcal I_X=36N I_{\rm ad},
\qquad
|\nabla\lambda_a|^2=V_{aa}\le8\lambda_a,
\qquad
V_{ab}\le4(\lambda_a+\lambda_b),\\
\lambda_a\le g/16,\quad \lambda_{k+1}>g
\quad\Longrightarrow\quad
\sum_{b>k}\frac{V_{ab}}{\lambda_b-\lambda_a}
\le\frac{24}{5}N.
\end{gathered}
\tag{3}
\]

The last bound holds for every eigenvector below \(g/16\), not only when the entire low cluster is that small. It uses the strong spectral projection onto indices \(b>k\). Its proof retains the exact identity
\(\sum_I A_IA_t^2A_I=\{\mathcal I_X,A_t^2\}/2-\lambda_aA_t^2+\sum_I[A_I,A_t]^*[A_I,A_t]\),
where \(A_I=\operatorname{ad}_{X_I}\), \(A_t=\operatorname{ad}_{t_a}\). Thus (3) has no dependence on \(k\) or the size of \(X\). The first two eigenvalue formulas hold almost everywhere at crossings; symmetric spectral functions below remain smooth.

## Full spectral soft minimum

For \(\delta>0\), define on the entire original configuration space

\[
\begin{gathered}
r_a=(\lambda_a+\delta)^{-1},\qquad
S=\sum_{a=1}^d r_a^p,\qquad
F_\delta=-\frac1p\log S,\\
w_a=\frac{r_a^p}{S},\qquad
f_a=\frac{r_a^{p+1}}S=w_ar_a,\qquad
U_\delta=\sum_{a=1}^d f_a.
\end{gathered}
\tag{4}
\]

The symbols \(f_a\) in (4) are scalar spectral weights; \(f(X)\) remains the test vector. Since
\(S=\operatorname{Tr}_{\rm ad}(\mathcal I_X+\delta I)^{-p}>0\),
the function \(F_\delta\) is smooth everywhere, including at repeated or zero inertia eigenvalues. No spectral cluster or eigenvector frame is selected.

The weights satisfy \(\sum_aw_a=1\). Convexity of the squared norm and (3) give

\[
\begin{aligned}
|\nabla F_\delta|^2
&=\left|\sum_aw_a\frac{\nabla\lambda_a}{\lambda_a+\delta}\right|^2\\
&\le\sum_aw_a\frac{|\nabla\lambda_a|^2}{(\lambda_a+\delta)^2}
\le8\sum_aw_a\frac{\lambda_a}{(\lambda_a+\delta)^2}
\le8U_\delta.
\end{aligned}
\tag{5}
\]

Power means give a converse comparison to the smallest inverse eigenvalue:

\[
U_\delta
=\frac{\sum_ar_a^{p+1}}{\sum_ar_a^p}
\ge d^{-1/p}S^{1/p}
\ge\frac{d^{-1/p}}{\lambda_1+\delta}
\ge\frac1{2(\lambda_1+\delta)}.
\tag{6}
\]

Indeed \(\log d<2\log N\le p/2\), so \(d^{-1/p}>e^{-1/2}>1/2\). This estimate is uniform in \(k\).

## Hessian and pair estimate

As a function of the eigenvalues, \(F_\delta\) has first derivatives \(f_a\) and Hessian

\[
\frac{\partial F_\delta}{\partial\lambda_a}=f_a,
\qquad
\frac{\partial^2F_\delta}{\partial\lambda_a\partial\lambda_b}
=-(p+1)\frac{r_a^{p+2}}S\,\delta_{ab}
+p f_af_b.
\tag{7}
\]

Combining this with eigenvalue differentiation and (3) gives

\[
\begin{aligned}
\Delta F_\delta
={}&36NU_\delta
-(p+1)\sum_a\frac{r_a^{p+2}}S V_{aa}
+p|\nabla F_\delta|^2\\
&-2\sum_{a<b}
\frac{f_a-f_b}{\lambda_b-\lambda_a}V_{ab}.
\end{aligned}
\tag{8}
\]

At equal eigenvalues each divided difference is interpreted by its continuous limit. Since \(F_\delta\) is a smooth symmetric spectral function, (8) holds there by spectral differentiation as well. The last term is nonpositive. The positive gradient term will be discarded, while the diagonal subtraction obeys

\[
(p+1)\sum_a\frac{r_a^{p+2}}S V_{aa}
\le8(p+1)\sum_a\frac{\lambda_ar_a^{p+2}}S
\le8(p+1)U_\delta.
\tag{9}
\]

For \(a<b\), let \(x=\lambda_a+\delta\), \(y=\lambda_b+\delta\), and \(q=x/y\in(0,1]\). The identity
\(f_b=f_aq^{p+1}\), the bound \(\lambda_a+\lambda_b\le x+y\), and
\(1-q^{p+1}\le(p+1)(1-q)\) imply

\[
\begin{aligned}
\frac{f_a-f_b}{\lambda_b-\lambda_a}(\lambda_a+\lambda_b)
&\le f_a\frac{(1-q^{p+1})(1+q)}{1-q}\\
&\le2(p+1)f_a,\\
2\frac{f_a-f_b}{\lambda_b-\lambda_a}V_{ab}
&\le16(p+1)f_a.
\end{aligned}
\tag{10}
\]

The inequalities at \(q=1\) use their limits. They remain valid when an unregularized eigenvalue vanishes.

## Complete pair decomposition

Work on the part of \(\mathcal U_{k+1,g}\) where

\[
\lambda_1\le g/512,\qquad 0<\delta\le g/512.
\tag{11}
\]

Partition the pairs \(a<b\) in (8) into three disjoint classes: both indices at most \(k\); a mixed pair \(a\le k<b\) with \(\lambda_a\le g/16\); and every remaining pair. For the first class, (10) gives

\[
2\sum_{a<b\le k}
\frac{f_a-f_b}{\lambda_b-\lambda_a}V_{ab}
\le16(p+1)\sum_{a\le k}(k-a)f_a
\le16(p+1)(k-1)U_\delta.
\tag{12}
\]

For the second class, drop \(f_b\ge0\) and use the strong contraction in (3):

\[
2\sum_{\substack{a\le k<b\\\lambda_a\le g/16}}
\frac{f_a-f_b}{\lambda_b-\lambda_a}V_{ab}
\le\frac{48}{5}N
\sum_{\substack{a\le k\\\lambda_a\le g/16}}f_a
\le\frac{48}{5}N U_\delta.
\tag{13}
\]

Every remaining pair has its smaller index satisfying \(\lambda_a>g/16\). This includes all pairs with \(a>k\), since \(\lambda_{k+1}>g\). By (11), \(\lambda_1+\delta\le g/256\), whereas \(\lambda_a+\delta>g/16\). Consequently

\[
f_a=\frac{r_a^{p+1}}S
\le r_a\left(\frac{r_a}{r_1}\right)^p
\le\frac{16}{g}\,16^{-p}
\qquad(\lambda_a>g/16).
\tag{14}
\]

There are at most \(d^2\) remaining pairs. Equations (10) and (14) bound their full subtraction by

\[
\begin{aligned}
E_{\rm tail}
&\le\frac{256(p+1)d^2\,16^{-p}}g\\
&\le\frac{4}{N^3g}\le\frac1g.
\end{aligned}
\tag{15}
\]

For completeness, \(p+1\le4\log(2N)+2\le4N\) for \(N\ge2\), and
\(16^{-p}\le(2N)^{-4\log16}\le(2N)^{-8}\).
Together with \(d^2\le N^4\), these give the second line. This tail allowance has no factor \(k\).

The three classes exhaust all pairs. Combining (8)–(9), (12)–(13), and (15), and using the condition in (1), proves

\[
\boxed{
\begin{aligned}
\Delta F_\delta
&\ge\left[\frac{132}{5}N-(16k-8)(p+1)\right]U_\delta
-\frac1g\\
&\ge18N U_\delta-\frac1g,
\qquad
|\nabla F_\delta|^2\le8U_\delta.
\end{aligned}
}
\tag{16}
\]

Indeed \((16k-8)(p+1)\le16k(p+1)\le8N\), leaving \(92N/5>18N\). The only restrictions for (16) are the actual spectral region, (1), and (11); no smallness of \(\lambda_2,\ldots,\lambda_k\) is assumed.

## Local and global form

Set \(\phi_\delta=\exp[-(9N/8)F_\delta]>0\). Equations (5)–(6) and (16) yield on (11)

\[
\begin{aligned}
-\frac{\Delta\phi_\delta}{\phi_\delta}
&=\frac{9N}{8}\Delta F_\delta
-\frac{81N^2}{64}|\nabla F_\delta|^2\\
&\ge\frac{81N^2}{8}U_\delta-\frac{9N}{8g}
\ge\frac{81N^2}{16(\lambda_1+\delta)}-\frac{9N}{8g}.
\end{aligned}
\tag{17}
\]

The positive function \(\phi_\delta\) is smooth on the entire configuration space. Its componentwise ground-state identity can therefore be integrated against a compactly supported \(H^1\) test in \(\mathcal U_{k+1,g}\) whose support has \(\lambda_1\le g/512\), without any eigenvalue-crossing boundary. Monotone convergence as \(\delta\downarrow0\) gives

\[
\int\frac{\|f\|^2}{\lambda_1}\,dX
\le\frac{16}{81N^2}\int\|\nabla f\|^2\,dX
+\frac{2}{9Ng}\|f\|^2
\quad\text{on that weak support}.
\tag{18}
\]

Use the fixed smooth transition \(\vartheta\) from the low-spectrum source: it is zero on \([0,1]\), equals \(\pi/2\) on \([2,\infty)\), and satisfies \(|\vartheta'|\le2\). A single scalar partition suffices:

\[
\begin{gathered}
\theta(X)=\vartheta(1024\lambda_1(X)/g),\qquad
\chi_{\rm w}=\cos\theta,\qquad
\chi_{\rm r}=\sin\theta,\qquad
\chi_{\rm w}^2+\chi_{\rm r}^2=1,\\
\sum_{\nu={\rm w,r}}|\nabla\chi_\nu|^2
=|\nabla\theta|^2
\le(2048/g)^2(8g/512)=65536/g.
\end{gathered}
\tag{19}
\]

The weak support has \(\lambda_1\le g/512\), while the regular support has \(\lambda_1\ge g/1024\). These gauge-invariant cutoffs are locally Lipschitz, so their exact IMS identity is valid. For \(f\in C_c^\infty(\mathcal U_{k+1,g})\), apply (18) to \(\chi_{\rm w}f\), the scalar inverse bound to \(\chi_{\rm r}f\), and add the nonnegative unused regular gradient. This gives

\[
\begin{aligned}
\int\frac{\|f\|^2}{\lambda_1}\,dX
&\le\frac{16}{81N^2}\int\|\nabla f\|^2\,dX\\
&\quad+\frac1g\left[
1024+\frac{16\cdot65536}{81N^2}+\frac{2}{9N}
\right]\|f\|^2\\
&\le\frac{16}{81N^2}\int\|\nabla f\|^2\,dX
+\frac{5000}{g}\|f\|^2.
\end{aligned}
\tag{20}
\]

The bracket is decreasing in \(N\ge2\), and its value at two is
\(1024+1048576/324+1/9<5000\). This proves the precise \(k\)-independent statement (2).

## Complete Dirichlet domain

Compact-core approximation and lower semicontinuity of the positive inverse-inertia multiplication form extend (20) to all of \(H_0^1(\mathcal U_{k+1,g})\). The proof is componentwise and has made no gauge restriction. Gauge averaging of approximants preserves support in this invariant open set, so the same conclusion holds on every physical representation subspace, with the full fermion space retained.

The original componentwise confinement estimate puts every Hamiltonian Dirichlet form vector in this kinetic domain. There is also form density away from zero inertia. Let \(\eta\) be smooth, zero on \([0,1]\), one on \([4,\infty)\), with \(|\eta'|\le1\), and define \(\kappa_\epsilon=\eta(\lambda_1/\epsilon^2)\). Equation (3) gives

\[
|\nabla\kappa_\epsilon|^2
\le\frac{128}{\lambda_1}
\mathbf1_{\{\epsilon^2<\lambda_1<4\epsilon^2\}}.
\tag{21}
\]

The inverse-inertia integral is finite by (2), so absolute continuity makes the cutoff derivative contribution tend to zero. Dominated convergence handles the other kinetic term. For compact core tests, the original quartic, mass, and Yukawa multipliers are bounded on their compact support, so their forms also converge. Smoothing each product inside its positive-inertia support, followed by gauge averaging and a diagonal approximation, proves density of the smooth core away from \(\lambda_1=0\) in the complete original Hamiltonian Dirichlet form domain. No new physical boundary is imposed there.

The singular inertia set is the zero set of a nonzero polynomial and is null; an irreducible spin tuple verifies nonvanishing. All regularized functions used above were nevertheless smooth on that set. No probability statement or singular-set removal was assumed in the argument.

## Scope

The admissible choice \(k=\lfloor N/[2(p+1)]\rfloor\), once positive, grows as \(N/(8\log N)\). The constants in (2) hold uniformly for this choice and for arbitrary positive thresholds \(g=g_N\). In particular there is no hidden factor \(k\) or \(\log N\) in its scalar remainder.

For a separate charge frame satisfying the indicated row estimate, the original physical kinetic normalization gives the conditional consequence

\[
\frac1{2N}\int
\frac{C N\log(2N)}{\lambda_1}\|f\|^2\,dX
\le\frac{16C\log(2N)}{81N}T[f]
+\frac{2500C\log(2N)}g\|f\|^2.
\tag{22}
\]

This theorem supplies the Hardy form and source-domain statement only. It constructs neither the frame nor its auxiliary label energy, estimates no actual Gibbs probability, and proves no heat comparison by itself. The Dirichlet boundary at \(\lambda_{k+1}=g\) is retained. No unrestricted adjoint ratio, rank limit, regulator-removal limit, or low-temperature coefficient follows without the separate normalization and heat arguments.
