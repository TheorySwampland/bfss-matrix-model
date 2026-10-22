# Rank comparison of scalar mass laws

The actual BFSS BMV mass law admits a one-sided Laplace comparison with an independent product of two inherited internal blocks and their relative center, at sufficiently large scalar mass. The logarithmic difference is of order \(nk\), where \(N=n+k\), with its sign fixed by the omitted transverse oscillator degrees of freedom. Thus this particular convolution cannot give a lower comparison with error \(O(N)\) for a macroscopic split. Completing it with all free transverse modes removes the leading mass-response difference but leaves an extensive, rigorously bounded entropy discrepancy in the unanchored trace.

Two further consequences concern the actual Hamiltonian. Convex secants give rank-uniform large-mass estimates for both the scalar response and the canonical energy. Also, the BMV laws normalized by \(N^2\) cannot be stochastically increasing with rank; at sufficiently large anchor mass, a fixed pair of ranks is not ordered in either direction. These statements do not establish a full-sequence pressure or energy limit at any fixed mass.

The [entry](../ENTRY.md) was reread in full for this continuation. The [input authority](../input/README.md) and [problem](../input/21-bfss-low-temperature-energy.md) fix the ordinary full-singlet trace, \(\lambda=1\), the scalar mass, and the energy zero. The Markdown style skill was applied. The arguments use the proved [scalar mass representation and large-mass envelope](scalar-mass-laplace.md), the old [exact internal block dilation](../../bfss-low-temperature-energy/work/planar-existence.md#block-scaling), and the old [fermion-singlet entropy limit](../../bfss-low-temperature-energy/work/cutoff-rank-comparison.md#exact-result). The new deductions have not undergone independent review.

## Response and energy at large mass

Use

\[
d_N=N^2-1,\qquad
Z_N(\beta,m)=\operatorname{Tr}_{\mathrm{singlet}}e^{-\beta H_{N,m}},
\qquad
p_N(\beta,s)=N^{-2}\log Z_N(\beta,\sqrt s).
\tag{1}
\]

Let \(M_N\) be the fermion-singlet multiplicity. Equation (24) of the [scalar mass note](scalar-mass-laplace.md#large-mass-boundary-value), with \(\varepsilon=1/2\), gives the exact decomposition

\[
\log Z_N(\beta,m)
=\log M_N-\frac92\beta d_Nm+\mathcal R_N(\beta,m),
\tag{2}
\]

where

\[
-\frac{9\beta d_N}{m^2}
\le\mathcal R_N(\beta,m)
\le\frac{240\beta d_N}{m^2}
+9d_N\ell(\beta m/2),
\qquad
\ell(z)=-\log(1-e^{-z}).
\tag{3}
\]

Consequently, for fixed \(\beta>0\),

\[
p_N(\beta,s)=\frac{\log M_N}{N^2}
-\frac{9\beta d_N}{2N^2}\sqrt s+r_N(\beta,s),
\qquad
|r_N(\beta,s)|\le\frac{C_\beta}{s},
\tag{4}
\]

uniformly in \(N\) for sufficiently large \(s\). The same bound is uniform when \(\beta\) ranges over a compact positive interval.

**Derivative lemma.** Suppose \(f_j\) are differentiable convex functions on a positive half-line, and

\[
f_j(s)=c_j-a_j\sqrt s+r_j(s),\qquad
0\le a_j\le A,\qquad |r_j(s)|\le C/s
\]

uniformly in \(j\). Then

\[
\left|f_j'(s)+\frac{a_j}{2\sqrt s}\right|
\le C' s^{-5/4}
\tag{5}
\]

for all sufficiently large \(s\), uniformly in \(j\).

To prove (5), put \(h=s^{1/4}\), so \(h\le s/2\) at large \(s\). Convexity places \(f_j'(s)\) between its backward and forward secants. The two secants of \(-a_j\sqrt s\) differ from \(-a_j/(2\sqrt s)\) by at most \(C_Ah s^{-3/2}\). The remainder contributes at most \(C/(sh)\). Both terms are \(O(s^{-5/4})\). This argument differentiates no uncontrolled remainder.

The pressure is convex in \(s\). Applying (5) to (4), and using the BMV law \(\mathbb P_{N,\beta,s}\) from the scalar mass note, proves

\[
\frac{\mathbb E_{N,\beta,s}Y}{N^2}
=-\partial_s p_N(\beta,s)
=\frac{9\beta d_N}{4N^2\sqrt s}+O_\beta(s^{-5/4}).
\tag{6}
\]

Equivalently, \(\mathbb E Y=\beta\langle W\rangle\) has normalized error \(O_\beta(m^{-5/2})\) beyond the oscillator term. The estimate is uniform in rank.

There is a stronger error for the canonical energy because the principal term in (4) is affine in \(\beta\). Fix a compact interval \(I\subset(0,\infty)\) and apply convex secants in \(\beta\), with a fixed positive step contained in a slightly larger compact interval. The constant \(\log M_N/N^2\) cancels and (3) bounds the remainder on both sides. Thus

\[
\boxed{\quad
E_{N,m}(1/\beta)
=\frac{9d_N}{2N^2}m+O_I(m^{-2}),
\qquad \beta\in I,\quad m\to\infty,
\quad}
\tag{7}
\]

uniformly in \(N\ge2\). Here \(E_{N,m}\) is exactly the unshifted normalized energy in the problem. In particular the error in (7) does not vanish as \(N\to\infty\) at a fixed \(m\); it is not an energy-limit theorem.

## Inherited block measure

Let \(N=n+k\), with \(n,k\ge2\), and put

\[
x=n/N,\qquad y=k/N.
\]

An isolated internal \(n\)-block inherits kinetic coefficient \(1/(2N)\), quartic coefficient \(N/4\), and scalar coefficient \(Nm^2/2\). The exact unitary dilation gives

\[
H^{\mathrm{int}}_{n;N,m}\simeq
x^{1/3}H_{n,m/x^{1/3}},
\]

and therefore its singlet trace is

\[
Z^{\mathrm{int}}_{n;N}(\beta,m)
=Z_n(\beta x^{1/3},m/x^{1/3}).
\tag{8}
\]

Both transformed parameters are retained. This is the exact isolated internal trace, not a subspace restriction of the full rank-\(N\) Hilbert space.

Write \(\nu_{j,\beta}\) for the BMV measure satisfying \(Z_j(\beta,\sqrt s)=\int e^{-s u}\nu_{j,\beta}(du)\), and let \(D_a(u)=au\). Uniqueness of that representation turns (8) into

\[
\nu^{\mathrm{int}}_{n;N,\beta}
=(D_{x^{-2/3}})_\#\nu_{n,\beta x^{1/3}}.
\tag{9}
\]

For the nine relative-center bosons and sixteen real relative-center fermions, take the exact independent oscillator factor

\[
Z_c(\beta,m)=256[2\sinh(\beta m/2)]^{-9}.
\tag{10}
\]

The center kinetic mass depends on the chosen normalized center coordinate, but its frequency is exactly \(m\); hence (10) is independent of that choice. Let \(\nu_{c,\beta}\) be its positive BMV measure.

Define the independent block product

\[
\mathcal B_{n,k}(\beta,m)
=Z^{\mathrm{int}}_{n;N}(\beta,m)
 Z^{\mathrm{int}}_{k;N}(\beta,m)Z_c(\beta,m).
\tag{11}
\]

Its measure is exactly the convolution

\[
\nu^{\mathcal B}_{n,k,\beta}
=\nu^{\mathrm{int}}_{n;N,\beta}
 *\nu^{\mathrm{int}}_{k;N,\beta}*\nu_{c,\beta}.
\tag{12}
\]

All positive exponential tilts are finite, so this convolution is locally finite and is unambiguously determined by its Laplace transform. At an anchor \(s_0=m_0^2>0\), normalized tilting converts (12) into convolution of probability laws. In terms of each rank's normalized variable \(U_j=Y_j/j^2\), the ambient normalized block variable is

\[
U_{\mathcal B}
\overset{\mathrm{law}}=
x^{4/3}U_{n;\,\beta x^{1/3},\,s_0/x^{2/3}}
+y^{4/3}U_{k;\,\beta y^{1/3},\,s_0/y^{2/3}}
+Y_{c;\beta,s_0}/N^2,
\tag{13}
\]

with independent summands. Equations (9) and (13) are the exact scaling relations needed for a rank comparison of these scalar laws. A same-parameter convolution of the rank-\(n\) and rank-\(k\) laws would be a different model.

## Actual anchored Laplace comparison

The product (11) contains

\[
9(d_n+d_k+1)=9(d_N-2nk)
\]

bosonic oscillator coordinates. Relative to the full model, it omits \(18nk\) real transverse coordinates. This missing extensive set produces a rigorous signed mass-response difference in the large-mass regime.

Substitute the transformed parameters in (3). Since \((\beta x^{1/3})(m/x^{1/3})=\beta m\), the internal remainder obeys

\[
-\frac{9\beta x d_n}{m^2}
\le\mathcal R_n^{\mathrm{int}}(\beta,m)
\le\frac{240\beta x d_n}{m^2}
+9d_n\ell(\beta m/2).
\tag{14}
\]

The corresponding formula holds for the \(k\)-block. Equations (10)–(14) give

\[
\begin{aligned}
N^{-2}\log\mathcal B_{n,k}(\beta,\sqrt s)
={}&\frac{\log M_n+\log M_k+8\log2}{N^2}\\
&-\frac{9\beta(d_N-2nk)}{2N^2}\sqrt s
+r^{\mathcal B}_{N,n,k}(\beta,s),\\
|r^{\mathcal B}_{N,n,k}(\beta,s)|
&\le C_\beta/s
\end{aligned}
\tag{15}
\]

at sufficiently large \(s\), uniformly in every split. This logarithm is convex in \(s\), as it is the sum of logarithms of positive-mass heat traces. Applying (5) to (15) and subtracting from (6) gives, with

\[
\mathcal D_{N,n,k}(s)
=\log Z_N(\beta,\sqrt s)
-\log\mathcal B_{n,k}(\beta,\sqrt s),
\]

the estimate

\[
\mathcal D_{N,n,k}'(s)
=-\frac{9\beta nk}{2\sqrt s}
+O_\beta(N^2s^{-5/4}).
\tag{16}
\]

**Theorem.** Fix \(\beta>0\) and \(0<\delta<1/2\). There is \(m_*(\beta,\delta)<\infty\) such that, for every rank split satisfying \(n,k\ge\delta N\) and every \(m\ge m_0\ge m_*(\beta,\delta)\),

\[
\boxed{\quad
-\frac{27}{2}\beta nk(m-m_0)
\le
\log\frac{Z_N(\beta,m)/Z_N(\beta,m_0)}
{\mathcal B_{n,k}(\beta,m)/\mathcal B_{n,k}(\beta,m_0)}
\le
-\frac92\beta nk(m-m_0).
\quad}
\tag{17}
\]

Indeed, \(nk\ge\delta(1-\delta)N^2\). Increase \(m_*\) until the error in (16) has magnitude at most \(9\beta nk/(4\sqrt s)\) for every \(s\ge m_*^2\), uniformly in rank and split. Integrating the resulting derivative bounds from \(m_0^2\) to \(m^2\) proves (17).

Every ratio in (17) is the Laplace transform of its exact anchored BMV law at \(h=m^2-m_0^2\). Thus the upper inequality is an actual one-sided Laplace-transform comparison between the full rank-\(N\) law and the convolution (12). The quantitative loss is proportional to \(nk\), not to \(N\). At any fixed positive mass increment \(m-m_0\), no lower bound of the form

\[
\frac{Z_N(\beta,m)}{Z_N(\beta,m_0)}
\ge e^{-C_{\beta,m,m_0}N}
\frac{\mathcal B_{n,k}(\beta,m)}{\mathcal B_{n,k}(\beta,m_0)}
\tag{18}
\]

can hold uniformly over macroscopic splits and arbitrarily large ranks in this large-mass range.

This is a comparison of actual traces and their exact positive mass laws. It is stronger than a failure of one Gaussian trial state, but narrower than an obstruction to all rank comparisons. In particular, (17) does not include a transverse interacting trace, and it does not extend the comparison to the small-mass regime required by the problem.

## Free transverse completion

It is natural to restore the missing oscillator and Clifford dimensions by adjoining \(18nk\) free bosons and \(32nk\) real fermions. The corresponding factor is

\[
Z_\perp^{\mathrm{free}}(\beta,m)
=2^{16nk}[2\sinh(\beta m/2)]^{-18nk},
\qquad
\mathcal B^{\mathrm{free}}_{n,k}
=\mathcal B_{n,k} Z_\perp^{\mathrm{free}}.
\tag{19}
\]

The added fermions here are unrestricted ancillas; this definition imposes no full \(SU(N)\) singlet condition. The oscillator zero-point term of \(\mathcal B^{\mathrm{free}}\) exactly matches that of \(Z_N\).

Define

\[
\Delta S_{N,n,k}
=\log M_N-\log M_n-\log M_k-8\log2.
\]

Equations (2), (10), and (14) give the exact identities

\[
\begin{aligned}
\log\frac{Z_N}{\mathcal B_{n,k}}
={}&\Delta S_{N,n,k}-9\beta nkm\\
&+\mathcal R_N-\mathcal R_n^{\mathrm{int}}
-\mathcal R_k^{\mathrm{int}}-9\ell(\beta m),\\
\log\frac{Z_N}{\mathcal B^{\mathrm{free}}_{n,k}}
={}&\Delta S_{N,n,k}-16nk\log2\\
&+\mathcal R_N-\mathcal R_n^{\mathrm{int}}
-\mathcal R_k^{\mathrm{int}}
-9(2nk+1)\ell(\beta m).
\end{aligned}
\tag{20}
\]

The omitted arguments in (20) are the same \((\beta,m)\). The established full-sequence fermion entropy \(N^{-2}\log M_N\to s_F\) implies

\[
\frac{\Delta S_{N,n,k}}{nk}\longrightarrow2s_F
\tag{21}
\]

uniformly over \(n,k\ge\delta N\). Indeed the three entropy remainders are \(o(N^2)\) uniformly on that rank range, and \(nk\ge\delta(1-\delta)N^2\).

Using (3) and (14) in (20), the upper and lower rank accumulation values consequently satisfy

\[
\begin{aligned}
\frac1{nk}\log\frac{Z_N}{\mathcal B_{n,k}}
&=2s_F-9\beta m
+O_{\beta,\delta}(m^{-2})
+O_\delta(\ell(\beta m/2))+o_N(1),\\
\frac1{nk}\log\frac{Z_N}{\mathcal B^{\mathrm{free}}_{n,k}}
&=2s_F-16\log2
+O_{\beta,\delta}(m^{-2})
+O_\delta(\ell(\beta m/2))+o_N(1).
\end{aligned}
\tag{22}
\]

The \(o_N(1)\) terms are uniform over those splits. Equation (22) states an envelope bound, not an asserted convergence of either interacting pressure at fixed \(m\).

The old entropy theorem gives \(s_F\le8\log2-1\). Hence the second constant is at most \(-2\). For sufficiently large fixed \(m\) and then sufficiently large \(N\),

\[
Z_N(\beta,m)\le e^{-nk}\,
\mathcal B^{\mathrm{free}}_{n,k}(\beta,m),
\qquad n,k\ge\delta N.
\tag{23}
\]

Thus this free completion has an extensive actual BFSS trace discrepancy even after the bosonic zero-point energies agree. Any unanchored lower comparison with only an \(O(N)\) logarithmic correction fails for this completion as well.

The conclusion for anchored laws is different. The entropy term in (20) is independent of mass and cancels upon anchoring. The leading term of (17) also cancels after inclusion of the transverse oscillators. The present estimates then leave an \(O_\beta(N^2/m^2)\) bound for finite mass differences, not an \(O(N)\) bound and not a signed comparison. Therefore (23) cannot be used as a claim that every anchored comparison with a fully completed reference fails. Such a comparison would have to control the remaining interacting and gauge correlations.

## Failure of direct stochastic rank ordering

There is a separate obstruction for comparisons of the normalized actual rank laws at the same parameters. Fix \(\beta>0\) and an anchor \(s_0>0\), and set

\[
U_N=Y_{N,\beta,s_0}/N^2.
\]

The full-singlet partition function diverges as the mass decreases to zero at each fixed rank. The old [fixed-rank Cartan lower bound](../../bfss-low-temperature-energy/work/fixed-rank-cartesian-infrared.md) proves this for every \(N\); no matching infrared upper bound is needed here. The BMV representation therefore gives the exact exponential-moment threshold

\[
\mathbb E e^{\theta U_N}
=\frac{Z_N(\beta,\sqrt{s_0-\theta/N^2})}
{Z_N(\beta,\sqrt{s_0})}<\infty
\quad\text{for }\theta<N^2s_0,
\]

\[
\mathbb E e^{\theta U_N}=\infty
\quad\text{for }\theta\ge N^2s_0.
\tag{24}
\]

At the endpoint, the last statement follows from monotone convergence to the infinite total mass of the unanchored BMV measure. For larger \(\theta\), the integrand is larger.

If \(N>n\), \(U_N\) cannot stochastically dominate \(U_n\), at any anchor. Choose \(\theta\) with \(n^2s_0\le\theta<N^2s_0\). First-order stochastic domination would imply

\[
\mathbb E e^{\theta U_N}\ge\mathbb E e^{\theta U_n},
\]

by applying it first to the bounded increasing functions \(\min\{e^{\theta u},L\}\) and then taking \(L\to\infty\). Equation (24) contradicts this.

At sufficiently large \(s_0\), the reverse order also fails for each fixed pair \(N>n\). By (6),

\[
\mathbb E U_N-\mathbb E U_n
=\frac{9\beta}{4\sqrt{s_0}}
\left(\frac1{n^2}-\frac1{N^2}\right)
+O_\beta(s_0^{-5/4})>0
\tag{25}
\]

once the anchor is sufficiently large, with the required threshold allowed to depend on the pair. Stochastic domination of \(U_N\) by \(U_n\) would give the opposite mean inequality.

This proves incomparability in first-order stochastic order for the actual normalized BFSS mass laws of any fixed distinct ranks at sufficiently large anchor mass. It does not rule out Laplace-transform order, which tests a smaller class of functions. Nor does it apply unchanged to the transformed block laws in (13): after ambient normalization their exponential-moment thresholds align at \(N^2s_0\), and their parameters differ from those of a same-mass rank comparison.

## Remaining comparison

The exact inherited scaling and convolution (9)–(13), together with (17), provide a concrete rank comparison at large mass. They also identify why the most direct \(O(N)\) error target fails when transverse modes are omitted. The completed reference (19) removes that particular mass-response defect, but an actual comparison of its anchored law with the full singlet law remains unproved.

The large-mass energy control (7) and the common pressure boundary asymptotic still allow different rank subsequences to differ by \(O(m^{-2})\) at every fixed mass. They supply no analytic continuation theorem into the small-mass regime. A full-sequence large-\(N\) pressure or energy theorem, the scalar regulator limit, and the specified \(t^{14/5}\) coefficient remain open.
