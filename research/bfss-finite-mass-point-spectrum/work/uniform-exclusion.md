# Uniform exclusion route

## Status

The available exterior estimate and supersymmetry identities do not exclude the positive point spectrum in the window $[a/(2N),b/(2N)]$. They do give two rank-independent inequalities with explicit constants, and a finite-moment restriction that rules out finite-mass branches whose raw matrix radius remains of order $\sqrt N$. The later [Interior escape bound](interior-escape.md) strengthens the latter restriction to a probability estimate without moment or virial assumptions: every normalized state of form energy $O(N^{-1})$ has probability $O(N^{-4})$ in each fixed ball $r\le L\sqrt N$. The unresolved alternative is an exact eigenbranch that spreads to larger radius.

The results below concern the canonical operator $h_N$ of [#70](../input/70-bfss-finite-mass-point-spectrum.md), without a mass deformation or a change of domain. Write

\[
r^2=\sum_{I=1}^9\operatorname{Tr}X_I^2,
\qquad
q_N(\psi)=\|h_N^{1/2}\psi\|^2.
\]

The accepted source is the September 24, 2026 threshold manuscript at source commit `adc7f1241b42e322a6451854ab7e4b4c146bf78a`. Its statements are used as allowed by [input authority](../input/README.md). No independent audit of that manuscript is undertaken here.

## Exterior estimate

Let $D_{N,u}$ denote any one unit-spinor undeformed supercharge. The source's [domain lemma](../input/openai/threshold-bound-state/sections/02-algebra.tex), `lem:domains`, gives

\[
\|D_{N,u}\psi\|^2=q_N(\psi).
\]

Its [exterior-estimate proposition](../input/openai/threshold-bound-state/sections/06-profiles.tex), `prop:exterior-estimate`, states

\[
\|rD_{N,u}F\|\ge c_N\|F\|,
\qquad \operatorname{supp}F\subset\{r>R_N\}.
\tag{1}
\]

The statement permits both constants to depend on rank, but the proof explicitly chooses $c_N=1/\sqrt2$. Only the radius threshold needs rank dependence in that construction. This matters: loss of a uniform coefficient is not the obstruction in applying this source to #70.

There is also a modest strengthening directly available from the same proof. Its fixed-annulus profile argument gives

\[
\liminf_{h\to\infty}\|rD_u(h,0)F_h\|
\ge\frac5{2\sqrt2}
\]

for normalized vectors on a fixed compact annulus. Consequently, for every fixed

\[
0<c<\frac5{2\sqrt2},
\]

there is a radius $R_{N,c}<\infty$ for which (1) holds with coefficient $c$ at every rank $N$.

To see this precisely, choose $\beta$ strictly between $c$ and $5/(2\sqrt2)$. On an annulus of fixed logarithmic width $A$, the source's contradiction argument gives an annular lower bound $\beta$ above some coupling threshold $H_{N,A,\beta}$. Choose $A$ so the logarithmic IMS error $C/A^2$ is less than $\beta^2-c^2$, and then choose the exterior radius as in the source. This proves the asserted coefficient. The argument supplies no bound on $H_{N,A,\beta}$ or on $R_{N,c}$ as $N\to\infty$.

### Hardy consequence

For every $0<\eta<9/8$, there is a rank-dependent exterior radius such that

\[
q_N(G)\ge\eta\int\frac{|G(x)|^2}{r^2}\,dx
\tag{2}
\]

for gauge-invariant form-domain vectors supported outside that radius. The coefficient $\eta$ is independent of rank.

Indeed, apply (1) to $F=r^{-1}G$. The Clifford symbol identity in the domain lemma gives

\[
\begin{aligned}
c\|G/r\|
&\le\|rD_{N,u}(r^{-1}G)\|\\
&\le\|D_{N,u}G\|+\frac1{\sqrt2}\|G/r\|.
\end{aligned}
\]

Thus (2) holds with $\eta=(c-1/\sqrt2)^2$ whenever $c>1/\sqrt2$. Letting $c\uparrow5/(2\sqrt2)$ supplies every $\eta<9/8$. For example, $c=\sqrt2$ gives the explicit coefficient $\eta=1/2$. Compactly supported vectors suffice for the calculation; the source's graph approximation extends it to the indicated form domain.

This is an inverse-square lower bound at infinity. It is compatible with essential spectrum starting at zero and with positive eigenvalues. It is not a positive spectral gap.

## Consequence for an exact eigenstate

Suppose $h_N\psi=\varepsilon\psi$, $\|\psi\|=1$, and $\varepsilon>0$. Then

\[
\|D_{N,u}\psi\|=\sqrt\varepsilon.
\]

The source's logarithmic-cutoff argument, `lem:intermediate-scales`, can be applied at coupling one without any radius-moment assumption. For $L\ge1$, $M>e^L R_{N,c}$, and $\rho>M$, it gives

\[
\left(\int_{M<r<\rho}|\psi|^2\right)^{1/2}
\le\frac1c\left(e^L\rho\sqrt\varepsilon+\frac C L\right).
\tag{3}
\]

Here $C$ is an absolute cutoff constant. To obtain (3), take $\chi=1$ on $(M,\rho)$, supported in $(Me^{-L},e^L\rho)$, with $|r\chi'|\le C/L$, and use

\[
c\|\chi\psi\|
\le\|r\chi D_{N,u}\psi\|+\|r[D_{N,u},\chi]\psi\|.
\]

In the target energy window $\varepsilon\le b/(2N)$, the right side becomes

\[
\frac1c\left(e^L\frac\rho{\sqrt N}\sqrt{\frac b2}+\frac C L\right).
\tag{4}
\]

The later [exterior-radius deduction](exterior-radius.md) proves that the seemingly favorable premise $R_{N,c}=o(\sqrt N)$ is impossible for a fixed positive coefficient. In fact, with $s_N=\sqrt{N^2-1}\,N^{-1/6}$,

\[
\liminf_{N\to\infty}R_{N,c}/s_N\ge3/4.
\]

The proof combines the accepted normalized zero state with the moment-free [radial barrier](radial-barrier.md), which improves the original constant $3/8$ to $3/4$. Thus the exterior estimate cannot begin below the $N^{5/6}$ scale. Its intermediate-annulus bound (4) cannot bridge directly to the sub-$\sqrt N$ wavelength region with a rank-independent coefficient. This is an obstruction to that analytic method, not a positive-eigenvalue exclusion theorem.

The exact scalar IMS identity also illustrates the limitation:

\[
q_N(\chi\psi)
=\varepsilon\|\chi\psi\|^2
 +\frac12\int|\nabla\chi|^2|\psi|^2.
\tag{5}
\]

Combining (2) and (5) controls a weighted exterior norm. The inverse-square weight vanishes in the far tail, so this combination alone cannot exclude a spreading eigenstate.

## Rotation and radius

The source's [exact rotation anticommutator](../input/openai/threshold-bound-state/sections/02-algebra.tex), `alg:rotation-exact`, yields a second rank-independent inequality.

Let $J_{12}$ be a generator of a unit rotation in the $12$ plane, with the source's sign convention. Suppose an exact normalized eigenvector also satisfies

\[
J_{12}\psi=m\psi,\qquad r\psi\in L^2.
\]

Then

\[
\boxed{\quad \varepsilon\langle r^2\rangle_\psi\ge\frac{m^2}{2}.\quad}
\tag{6}
\]

For completeness, set $F_{12}=1$, $F_{21}=-1$ in the source's primitive. Its spin matrices are

\[
P_1=-\gamma^2/16,\quad P_2=\gamma^1/16,
\quad P_i=\gamma^{i12}/56\quad(3\le i\le9).
\]

The Clifford relation and trace orthogonality of gamma monomials give the multiplication-operator identity

\[
\sum_{\nu=1}^{16}M_{v_\nu}(F)^2
=\frac1{32}\sum_A\bigl((x_1^A)^2+(x_2^A)^2\bigr)
 +\frac1{392}\sum_{i=3}^9\sum_A(x_i^A)^2
\le\frac{r^2}{32}.
\]

Since $\sum_\nu\|D_{v_\nu}\psi\|^2=16\varepsilon$, the rotation anticommutator and Cauchy–Schwarz give

\[
|m|
\le2\sqrt{16\varepsilon}\sqrt{\langle r^2\rangle/32}
=\sqrt{2\varepsilon\langle r^2\rangle}.
\]

The identity extends from the compact core by radial cutoffs under the stated moment and generator-domain hypotheses. These hypotheses must be retained; $\psi\in D(h_N)$ alone is not a stated finite-second-moment theorem.

For a highest-weight vector in Spin(9) type $\lambda$, use $m=\lambda_1$. In the finite-mass window this implies

\[
\langle r^2\rangle\ge\frac{N\lambda_1^2}{b}.
\]

This forces a large radius when angular momentum is large. It allows that radius to diverge, and gives no information in a singlet. The source's assertion that zero modes are rotational singlets therefore cannot be promoted to an exclusion of low positive energies.

## Virial restriction

Write the canonical Hamiltonian as $h_N=T+V+F$, where $T$ is quadratic in momentum, $V\ge0$ is the quartic bosonic potential, and $F$ is the fermionic term, linear in the bosonic coordinate. For stationary states for which the corresponding expectations and dilation commutator are justified,

\[
2\langle T\rangle-4\langle V\rangle-\langle F\rangle=0.
\]

Consequently

\[
\langle T\rangle=\langle V\rangle+\varepsilon/3,
\qquad
\langle F\rangle=2\varepsilon/3-2\langle V\rangle.
\tag{7}
\]

These equalities permit an arbitrarily small positive $\varepsilon$ through supersymmetric cancellation. The ordinary dilation commutator is not positive and supplies no exclusion theorem.

Combining (7) with the finite-energy Gram-matrix estimate of [Lin, arXiv:2302.04416v2](https://arxiv.org/abs/2302.04416v2), however, gives a useful restriction. The explicit finite-rank derivation is recorded in [Virial radius bound](virial-radius.md). Put $d=N^2-1$, let $v=\langle V\rangle$, and average a stationary state over Spin(9), which preserves $\varepsilon$, $v$, and total radius. Then $q=\langle\operatorname{Tr}X_1^2\rangle=\langle r^2\rangle/9$ obeys

\[
q\ge
\frac{(\varepsilon-3v)^2}{11664Nd}
 +\frac{27d^2}{8(\varepsilon+3v)}.
\tag{8}
\]

In particular, for $\varepsilon=O(N^{-1})$,

\[
\boxed{\quad
\langle r^2\rangle\ge
\left(\frac{27}{16}+o(1)\right)dN^{-1/3}
=\left(\frac{27}{16}+o(1)\right)N^{5/3}.
\quad}
\tag{9}
\]

Thus an exact branch satisfying the moment and stationary-commutator premises of [Virial radius bound](virial-radius.md) cannot simultaneously lie in the requested energy window and satisfy $\langle r^2\rangle=O(N)$. This obstructs extracting exact finite-mass eigenvectors from a construction whose radius stays of order $\sqrt N$, provided the moment bound and commutator control pass to those exact vectors.

An $L^2$ quasimode approximation alone does not pass an upper bound on the unbounded observable $r^2$. A small amount of norm at very large radius can carry the required second moment. Equation (9) is a radius bound, not a lower positive-energy gap, and does not resolve the unrestricted problem.

## Remaining estimate

The source's local cluster analysis is a fixed-rank, strong-coupling result. Under the unitary dilation $x=\sqrt N\,y$,

\[
Nh_N\ \simeq\ \mathcal H_N(N^{3/2},0).
\]

A candidate finite-mass sequence is therefore a changing-rank sequence at coupling $N^{3/2}$ with bounded positive energy. Applying the source's fixed-rank profile theorem along this sequence would require rank control of its radii, chart constants, fast inverses, and norm-exhaustion statements. The theorem does not state that control.

Even with it, one must still distinguish exact point spectrum from scattering profiles. An exterior Hardy estimate does not make that distinction. A proof of the negative answer needs additional control of an exact eigenstate's inner component and far tail, or a strict positive-commutator estimate on the full window with an error smaller than order $N^{-1}$. The accepted SU(2) positive-eigenvalue theorem shows why any proposed all-energy, all-rank exclusion from supersymmetry alone would have the wrong scope.

The [Interior escape bound](interior-escape.md) now supplies a stronger test of a candidate construction's full radius distribution without invoking (9)'s moment assumptions. The remaining task is to analyze candidates whose norm lies farther out. The subsequent [corrected-channel calculation](window-exclusion.md) identifies the exact leading cancellation and a sufficient charge-remainder estimate for massive-window exclusion. Its global and rank-uniform premises remain unproved. An attempt to infer exclusion from the zero-mode uniqueness theorem, from a common exterior Hardy coefficient, or from small supercharge norm by itself does not supply the missing step.
