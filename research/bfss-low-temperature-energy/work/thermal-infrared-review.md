# Thermal infrared review

This independent audit read [thermal-infrared-bound.md](thermal-infrared-bound.md) in full, together with the relevant pressure, thermal-scaling, and scalar-envelope derivations. The repository instruction, [entry](../ENTRY.md), and [complete problem](../input/problem.md) govern the review. The mathematical claims pass with their stated scope. Two malformed LaTeX commands were identified and repaired by the parent agent; no mathematical correction was found. Separate delegated checks independently confirmed the counting argument and retained-quartic comparison.

## Static functional

Equations (2)--(3) are proved lower bounds on the auxiliary Golden--Thompson expression $\mathcal G$, which itself bounds the actual trace from above. They are not lower bounds on the actual BFSS trace.

The commuting center has

\[
\sum_{i<j}|a_i-a_j|=\frac{8d}{3},\qquad
\operatorname{Tr}A^2=\frac{64d}{3N}.
\]

Consequently its static fermion-plus-mass minimum is $-32d/(3m^2)$. The sphere-net bound and Gaussian volume estimate are uniform in rank. On the thickened region, the quartic, regulator-cross, regulator-remainder, and Yukawa errors are respectively at most

\[
491520N^2,\qquad64N^2m^2,\qquad288N^2m^6,\qquad136N^2m^2.
\]

Their sum gives the stated constant $492008$. The thickness Jacobian is $m^{18d}$, and the volume factor $(\pi/N)^{9d/2}$ cancels the free heat-kernel power of $N$. Thus there is no unaccounted $N^2\log N$ loss. After taking rank first, the lower bound contains $32\beta/(3m^2)+18\log m+O_\beta(1)$, proving its divergence to $+\infty$.

This rules out mass-uniform planar control by this particular full-space static expression. It does not rule out a comparison retaining gauge projection or more quantum dynamics.

## Auxiliary transverse trace

Equation (8) is an exact trace for the stated frozen quadratic operator. Each positive root contributes sixteen real bosonic oscillators and sixteen complex fermion modes, giving the displayed ratio to power sixteen. The Cartan factor is also correct.

This operator omits indefinite transverse Yukawa terms, so its trace is not asserted to bound the BFSS trace. The collision argument is specifically at zero mass after removing the explicit Cartan factor: the root singularity $|\Delta|^{-16}$ times the Weyl factor $|\Delta|^2$ is not locally integrable. At positive mass that particular singularity is absent. The note preserves these distinctions.

## Actual trace and relative count

The scalar-envelope compression does prove the actual BFSS lower bound (9). Pointwise,

\[
\operatorname{Tr}R_X\le d/a,\qquad
\mathcal B(X)\le(N^3-N)/a^2=Nd/a^2.
\]

At $a=2$ the compressed potential is at most $d(6+m^2)$. Min-max gives the correct direction: full BFSS eigenvalues are no larger than the corresponding compression eigenvalues, which in turn are no larger than the invariant oscillator eigenvalues plus this constant. The oscillator trace is exactly

\[
e^{-\beta md/2}\prod_{j=2}^N(1-e^{-\beta mj})^{-1}.
\]

This verifies (9), including its vacuum factor, and the fixed-rank divergence exponent at least $N-1$ in (10). At fixed positive $m$, the product is bounded by its convergent infinite product, so its normalized logarithm tends to zero as $N\to\infty$. The lower bound therefore does not obstruct a finite massless planar pressure.

The relative-counting proposition is valid but conditional. Its premise must hold for every $u>0$ with one constant independent of all relevant ranks and masses. An asymptotic Weyl count or a separate absolute counting bound is insufficient. Including the ground-state atom,

\[
Z_K(\beta)=\beta\int_0^\infty e^{-\beta u}\mathcal N(u)\,du,
\qquad
Z_K(\beta/2)\le e^{DN^2}Z_K(\beta).
\]

The backward convex secant then gives $\langle K\rangle/N^2\le2D/\beta$. Restoring the physical ground energy proves (12). With the already proved uniform vacuum bound, this would bound thermal energy uniformly in mass. Neither the doubling premise nor the requested thermal limits are proved here.

## Retained quartic comparison

The fixed-rank scalar integral $A_N$ is finite. The [Austing--Wheater primary paper](https://arxiv.org/html/hep-th/0101071) covers dimension nine at every required rank; fixed changes of coordinates and positive quartic normalization do not affect convergence.

Equation (13) has the correct exponent. The free kernel contributes $s^{-9d/2}$ and quartic coordinate rescaling contributes $s^{-9d/4}$, giving $s^{-27d/4}$.

The comparison uses singlet positivity only. More explicitly, with $C=32\delta^2d/m^2$,

\[
Z_{N,m}\le e^{\beta C}
\operatorname{Tr}_{\rm singlet}e^{-\beta\delta(H_b\otimes1)}
\le e^{\beta C}2^{8d}\operatorname{Tr}_{\rm scalar}e^{-\beta\delta H_b}.
\]

This follows from form order and min-max, followed by trace enlargement. It does not require full-space supersymmetric positivity or operator monotonicity of the exponential. Optimizing gives $\delta^2=27m^2/(256\beta)$ and reproduces every coefficient in (15), subject to $\delta\le1$.

Equations (13)--(15) are unconditional at fixed rank. Their proposed planar improvement additionally requires $\sup_N N^{-2}\log A_N<\infty$, which is not supplied by fixed-rank convergence. Conditional on that bound, the pressure logarithmic coefficient is $27/4$, and an energy secant gives $(27/2)t\log(1/m)+O_t(1)$. This still leaves logarithmic mass deterioration and proves neither a mass-uniform thermal bound nor a full-sequence limit. The missing normalized prefactor was not investigated in this review.

## Formatting correction

The initial version of equations (14) and (15) each contained a literal U+000C form-feed character followed by `rac{27}{4}`, in place of the LaTeX command `\frac{27}{4}`. These occurred at file lines 279 and 291 respectively. The parent agent repaired them to the intended $-\frac{27}{4}\log(\beta\delta)$ and $+\frac{27}{4}\log(1/m)$. A subsequent scan confirmed that the source note contains no unexpected control characters. This reviewer made no source-note edits.
