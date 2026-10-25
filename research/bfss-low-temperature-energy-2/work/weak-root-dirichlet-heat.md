# Weak-root Dirichlet heat

A retained set of weak root coordinates has an extensive ordinary heat cost when its dimension is at most \(O(N^2/\log(e+D))\) and its physical radius is \(O(\sqrt N D)\). The dimension-dependent volume of a Euclidean ball removes the apparent extra \(\log N\). The estimate applies both to free kinetic energy with the retained fermions and to the complete frozen scalar-center supersymmetric oscillator, with its cancellation preserved.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The root count is the local density condition in [dense cloud variance profile](dense-cloud-variance-profile.md#local-density-criterion). The frozen oscillator and ambient normalization are those in [neutral fast oscillator heat](neutral-fast-oscillator-heat.md), and the scalar Mehler kernel was displayed in [fast oscillator matrix tail](fast-oscillator-matrix-tail.md#scalar-center-neutral-law). The ball estimate and the frequency split below are derived directly. No interaction, moving-chart, or joint-Gauss transfer is claimed. The deduction has not undergone independent review.

## Physical normalization

Select \(R\) real orthonormal normal matrix coordinates \(Y\), in the original Hilbert–Schmidt metric. The physical kinetic energy is

\[
T_Y=-\frac1{2N}\Delta_Y.
\]

Use \(q=\sqrt N\,Y\), including its unitary density factor. Then

\[
T_q=-\frac12\Delta_q.
\tag{1}
\]

If the selected coordinates are restricted by a physical radius bound

\[
|Y|^2\le C_0ND^2,
\]

the corresponding \(q\)-domain lies in the ball

\[
B_R(L),\qquad L^2=C_0N^2D^2.
\tag{2}
\]

The coordinate change contributes no multiplicative factor to an operator trace. Its effect is already contained in the radius \(L\).

## Free Dirichlet bound

Let \(\Omega\subset B_R(L)\) be any open set, and let \(T_\Omega^D\) be the Friedrichs Dirichlet realization of \(-\Delta_q/2\). The killed heat kernel is bounded above by the free heat kernel: on a smooth exhaustion this follows from the heat-equation maximum principle, and exhaustion gives the general open-set statement. Thus its diagonal obeys

\[
0\le K_\Omega(\beta;q,q)\le(2\pi\beta)^{-R/2}.
\]

Integrating the diagonal and using the exact ball volume gives

\[
\boxed{
\operatorname{Tr}e^{-\beta T_\Omega^D}
\le\frac{L^R}{(2\beta)^{R/2}\Gamma(R/2+1)}
\le\left(\frac{eL^2}{\beta R}\right)^{R/2},
\qquad R\ge1.
}
\tag{3}
\]

The second inequality uses \(\Gamma(x+1)\ge(x/e)^x\). If there are \(2R\) retained Majoranas, their ordinary Clifford dimension is \(2^R\). Treating them as zero-energy variables therefore gives

\[
\boxed{
\log\operatorname{Tr}_{\mathrm{boson}\otimes\mathrm{fermion}}
 e^{-\beta T_\Omega^D}
\le R\log2+
\frac R2\log\left(1+\frac{eL^2}{\beta R}\right).
}
\tag{4}
\]

The harmless addition of one in the logarithm makes this a nonnegative cost bound. A different fermion multiplicity bounded by \(e^{cR}\) only changes the first constant. If an orthogonal gauge action and its fermion action preserve both the domain and the operator, restriction to its invariant sector can only decrease this ordinary trace.

The small-dimensional volume factor is essential. Replacing the ball by an \(R\)-dimensional box of side \(O(ND)\) would introduce an artificial factor \(N^R\) without its compensating \(R^{-R/2}\).

## Completed scalar oscillator

A free-kinetic estimate alone does not allow one to discard the negative fermionic oscillator energy. That loss can be avoided in the exact frozen model. Take arbitrary frequencies \(r_1,\ldots,r_R>0\), and on the same domain define

\[
H_\Omega^D
=\left[
\frac12\sum_{j=1}^R(-\partial_{q_j}^2+r_j^2q_j^2)
\right]_\Omega^D
+\sum_{j=1}^R r_j\left(f_j^*f_j-\frac12\right).
\tag{5}
\]

There is one fermionic mode per real bosonic mode, as in each scalar-center completed fast oscillator. The fermionic matrix is constant in \(q\). Dirichlet semigroup domination for the scalar bosonic oscillator gives a diagonal upper bound by the whole-space Mehler kernel. Multiplying its one-dimensional diagonal by the fermion trace yields the positive factor

\[
\begin{aligned}
&2\cosh(\beta r/2)
\sqrt{\frac{r}{2\pi\sinh(\beta r)}}
\exp[-r\tanh(\beta r/2)q^2]\\
&\hspace{15mm}=
\sqrt{\frac{r\coth(\beta r/2)}\pi}
\exp[-r\tanh(\beta r/2)q^2].
\end{aligned}
\tag{6}
\]

Its integral over the line is \(\coth(\beta r/2)\). This keeps the exact boson–fermion ground-energy cancellation.

Separate the modes into

\[
\mathcal L=\{j:\beta r_j<1\},\qquad
\mathcal H=\{j:\beta r_j\ge1\},\qquad d=|\mathcal L|.
\tag{7}
\]

Every high-frequency factor in (6) has full-line integral at most \(\coth(1/2)<3\). For a low-frequency factor,

\[
r\coth(\beta r/2)\le3/\beta,
\]

so its pointwise prefactor is at most \(\sqrt{3/(\pi\beta)}\). The projection of \(\Omega\subset B_R(L)\) onto the \(d\) low coordinates is contained in \(B_d(L)\). Integrate the high coordinates over their whole spaces, bound the low Gaussian exponentials by one, and integrate over this projected ball. For \(d>0\),

\[
\operatorname{Tr}e^{-\beta H_\Omega^D}
\le3^{R-d}\frac{(3L^2/\beta)^{d/2}}{\Gamma(d/2+1)}
\le3^R\left(1+\frac{6eL^2}{\beta d}\right)^{d/2}.
\tag{8}
\]

For \(d=0\), the bound is simply \(3^R\). The function \(x\mapsto x\log(1+a/x)\) is increasing on \((0,\infty)\) for every \(a>0\), because its derivative is \(\log(1+a/x)-a/(a+x)>0\). Since \(d\le R\), both cases give

\[
\boxed{
\log\operatorname{Tr}e^{-\beta H_\Omega^D}
\le R\log3+
\frac R2\log\left(1+\frac{6eL^2}{\beta R}\right).
}
\tag{9}
\]

This is uniform over all frequencies, including frequencies tending to zero with rank and arbitrarily large frequencies. It does not incur a term proportional to \(\beta\sum_jr_j\). The domain need not factor over modes. If it is invariant under the central torus, the neutral Dirichlet trace is at most the full trace in (9).

The special form (5) matters. A general coupled Dirac square, a varying quadratic Hamiltonian, or a nontrivial coordinate metric is not replaced by (5) in this argument.

## Weak-root count

Let a cloud \(c_1,\ldots,c_N\in\mathbb R^9\) satisfy the local density condition

\[
\frac1N\#\{b\ne a:|c_b-c_a|\le r\}
\le A(r/D)^\nu,
\qquad 0<r\le D,
\quad \nu>0.
\tag{10}
\]

For a root cutoff \(0<\rho\le D\), retain all unordered pairs \(a<b\) with \(|c_a-c_b|\le\rho\). Each pair has sixteen real transverse bosonic modes and the same number of fermionic modes. Therefore their total real bosonic dimension obeys

\[
\boxed{
R\le8A N^2(\rho/D)^\nu,
\qquad R\le8N(N-1)<8N^2.
}
\tag{11}
\]

Choose

\[
\ell_D=\log(e+D),\qquad
\boxed{\rho=D\,\ell_D^{-1/\nu}.}
\tag{12}
\]

Then \(R\ell_D\le8A N^2\). This is a count of retained coordinates; no weak coordinate, fermion, or coupling has been deleted by (11).

## Extensive heat cost

Insert \(L^2=C_0N^2D^2\) into either (4) or (9). For \(R>0\), put \(a=R/N^2\). If \(\beta\ge\beta_0>0\), then

\[
\begin{aligned}
\log\left(1+\frac{C N^2D^2}{\beta R}\right)
&\le\log(1+CD^2/\beta_0)+\log_+(1/a)\\
&\le C_{C_0,\beta_0}+2\ell_D+\log_+(1/a).
\end{aligned}
\tag{13}
\]

The potentially dangerous rank term is bounded directly:

\[
R\log_+\frac{N^2}{R}
=N^2a\log_+(1/a)
\le N^2/e.
\tag{14}
\]

Equations (11)–(14) consequently prove the uniform model estimate

\[
\boxed{
\operatorname{Tr}e^{-\beta H_\Omega^D}
\le e^{C_{A,C_0,\beta_0}N^2},
\qquad \beta\ge\beta_0,
\qquad \Omega\subset B_R(\sqrt{C_0}\,ND),
}
\tag{15}
\]

for the completed scalar oscillator (5). The same statement holds for free kinetic energy with \(2R\) zero-energy Majoranas. If \(R=0\), the weak-sector Hilbert space is one-dimensional and its trace is one, so (15) still holds. The exponent \(\nu\) enters the cutoff choice (12); no lower bound such as \(\nu>2\) or \(\nu>4\) is required for this retained-coordinate estimate.

## Scope

The result supplies a rigorous extensive budget for a weak-root sector kept inside its actual physical-radius domain. It is compatible with a strong-root treatment that uses the cutoff \(\rho\), and it does not require a product domain. It also shows why the ordinary fermion trace need not create a weak-root zero-point debt in the frozen completed oscillator.

An actual angular operator comparison still has to retain the mixed weak–strong and slow–fast derivative terms, nonlinear supercharge contributions, the moving slice metric and measure, and the shared gauge constraint. The local density condition itself is not a consequence of the existing actual Hilbert–Schmidt tube estimate. Equation (15) therefore closes the stated model counting budget, not the full local Dirichlet heat theorem or the BFSS infrared limit.
