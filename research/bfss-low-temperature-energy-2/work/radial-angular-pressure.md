# Actual radial variational principle

The normalized physical BFSS pressure is asymptotically the maximum, over normalized radius, of the exact angular pressure minus the scalar mass penalty. The angular operator contains the original centrifugal, quartic and Yukawa terms. No large-rank angular limit is assumed in this comparison.

Put \(y=\sqrt W/N\), and write the exact radial half-density decomposition as

\[
H_s=-\frac1{4N^2}\partial_y^2+B_N(y)+sN^2y^2.
\]

Define

\[
f_N(\beta,y)=\frac1{N^2}\log\operatorname{Tr}_{\mathrm{ang},\mathrm{singlet}}
e^{-\beta B_N(y)},\qquad
p_N(\beta,s)=\frac1{N^2}\log Z_{N,\sqrt s}(\beta),
\]

\[
m_N(\beta,s)=\sup_{y>0}\{f_N(\beta,y)-\beta sy^2\}.
\]

For every compact rectangle \(\mathcal C\subset(0,\infty)_\beta\times(0,\infty)_s\), there is a constant \(C_{\mathcal C}\), independent of rank, such that

\[
\boxed{
-C_{\mathcal C}N^{-4/3}
\le p_N(\beta,s)-m_N(\beta,s)
\le C_{\mathcal C}\frac{\log(N+1)}{N^2},
\qquad (\beta,s)\in\mathcal C.
}
\tag{1}
\]

Thus the absolute difference is \(O_{\mathcal C}(N^{-4/3})\). The compactness restriction keeps the mass strictly positive. Neither a unique angular large-rank limit nor uniform control as mass vanishes is asserted.

The [entry](../ENTRY.md) was read in full. The angular form and its global lower bound are the ones in [angular heat trace reduction](angular-heat-trace-reduction.md). The exact interval Gibbs construction in [radial Gibbs localization](radial-gibbs-localization.md) motivates the interval comparison below, but the pressure estimate (1) uses a direct variational trial and does not require trace-norm convergence of a frozen state.

## Exact angular operator

Let \(d=N^2-1\), \(n=9d\), and \(\kappa_n=(n-1)(n-3)/4\). On the fixed physical angular Hilbert space,

\[
B_N(y)=T_{\mathrm{ang},N}(y)+V_N(y)+\mathcal F_N(y),
\qquad
T_{\mathrm{ang},N}(y)
=\frac{-\Delta_{S^{n-1}}+\kappa_n}{4N^2y^2}.
\tag{2}
\]

The three terms scale respectively as \(y^{-2}\), \(y^4\), and \(y\). The quartic term is nonnegative, and the actual fermion norm bound gives

\[
\|\mathcal F_N(y)\|\le8N\sqrt d\,y\le8N^2y.
\tag{3}
\]

The previous global radial form estimate also gives \(B_N(y)\succeq-Cd^{1/3}\) on every angular fiber. The angular operator is elliptic with compact resolvent at each positive radius. All angular traces below are over the full physical angular spectrum; no angular ground-state projection is made.

## Uniform angular heat envelope

The following explicit bounds hold for all \(N\ge2\), \(\beta,y>0\):

\[
\boxed{
-\beta\left[\frac{81}{16y^2}+\frac{64}{29}y^4\right]
\le f_N(\beta,y)
\le-\frac{39\beta}{16y^2}+8\beta y+8\log2
-9\log\left(1-e^{-25\beta/(16y^2)}\right).
}
\tag{4}
\]

For the upper bound, compare \(B_N(y)\) with \(T_{\mathrm{ang},N}(y)-8N^2y\), then enlarge the angular singlet space to the full sphere and fermion space. Scalar spherical harmonics of degree \(l\) have eigenvalue \(l(l+n-2)\) and multiplicity \(h_{n,l}\), with

\[
\sum_{l\ge0}h_{n,l}q^l=\frac{1-q^2}{(1-q)^n},\qquad 0<q<1.
\]

Use

\[
\frac{n-2}{4N^2}\ge\frac{25}{16},\qquad
\frac{\kappa_n}{4N^4}\ge\frac{39}{16},\qquad
\dim\mathcal F_N=2^{8d},
\]

and drop the numerator \(1-q^2\le1\). Taking the normalized logarithm proves the right side of (4).

For the lower bound, use the constant angular wavefunction tensored with an invariant fermion vacuum. Its Yukawa expectation is zero, and its exact quartic expectation at radius \(y\) is

\[
\langle V_N(y)\rangle_{\mathbb S}
=\frac{16N^4y^4}{9d+2}.
\tag{5}
\]

One way to compute (5) is to use the centered Gaussian density proportional to \(e^{-N|X|^2}\). Its quartic mean is \(9d\), its fourth radial moment is \(n(n+2)/(4N^2)\), and its radial and angular variables are independent. Homogeneity of the quartic term then gives (5). The constant angular trial vector has energy

\[
\frac{\kappa_n}{4N^2y^2}+\frac{16N^4y^4}{9d+2}.
\]

Spectral Jensen, together with \(\kappa_n/(4N^4)\le81/16\) and \(16N^2/(9d+2)\le64/29\), proves the lower side of (4).

In particular, \(f_N\) is uniformly bounded on every compact subset of \((0,\infty)_\beta\times(0,\infty)_y\). Convexity in \(\beta\), using secants on an enlarged inverse-temperature interval, gives a rank-uniform local Lipschitz bound in \(\beta\). Equivalently, the exact angular Gibbs mean obeys

\[
\left|\frac{\langle B_N(y)\rangle_{\mathrm{ang},\beta,y}}{N^2}\right|
\le C_{a,A,I},
\qquad \beta\in I,\quad a\le y\le A.
\tag{6}
\]

This is an angular Gibbs mean bound at fixed radius, distinct from the full interacting Gibbs expectation.

## Thermodynamic comparison on an interval

Let \(J\subset[a,A]\), \(y_0\in J\), \(|J|\le\delta\), and \(\epsilon=\delta/a\le1/12\). Write \(B_0=B_N(y_0)\). Homogeneity and \(|y/y_0-1|\le\epsilon\) imply

\[
\boxed{
(1-6\epsilon)B_0-56A\epsilon N^2
\preceq B_N(y)
\preceq(1+6\epsilon)B_0+56A\epsilon N^2,
\qquad y\in J.
}
\tag{7}
\]

Indeed, the relative changes of the kinetic, quartic and Yukawa coefficients are at most \(4\epsilon\), \(6\epsilon\), and \(\epsilon\), respectively. Therefore the absolute quadratic-form variation is bounded by

\[
6\epsilon\langle T_{\mathrm{ang},N}(y_0)+V_N(y_0)\rangle
+\epsilon\|\mathcal F_N(y_0)\|
\le6\epsilon\langle B_0\rangle+56A\epsilon N^2.
\]

This retains the signed Yukawa operator in \(B_0\). No pointwise differential energy density or mean-energy-to-operator inference is used.

Let \(H_{J,s}\) be the exact physical Dirichlet restriction to \(J\), and let \(Z_J(\beta,s)=\operatorname{Tr}e^{-\beta H_{J,s}}\). The scalar radial trace is

\[
z_{N,J}(\beta)
=\sum_{k=1}^\infty
\exp\left[-\frac{\beta\pi^2k^2}{4N^2|J|^2}\right].
\tag{8}
\]

The mass term varies by at most \(2sA\delta N^2\) on the interval. Applying min-max to (7) and factoring the frozen tensor sum gives

\[
\begin{aligned}
&z_{N,J}(\beta)\,
\Theta_{B,N}(\beta(1+6\epsilon),y_0)
e^{-\beta sN^2y_0^2-\beta N^2(56A\epsilon+2sA\delta)}\\
&\hspace{2em}\le Z_J(\beta,s)\\
&\hspace{2em}\le
z_{N,J}(\beta)\,
\Theta_{B,N}(\beta(1-6\epsilon),y_0)
e^{-\beta sN^2y_0^2+\beta N^2(56A\epsilon+2sA\delta)},
\end{aligned}
\tag{9}
\]

where \(\Theta_{B,N}=e^{N^2f_N}\). The local \(\beta\)-Lipschitz estimate therefore proves

\[
\boxed{
\frac{\log Z_J(\beta,s)}{N^2}
=\frac{\log z_{N,J}(\beta)}{N^2}
+f_N(\beta,y_0)-\beta sy_0^2
+O_{a,A,I,s_1}(\delta/a),
\qquad 0<s\le s_1.
}
\tag{10}
\]

The same form comparison proves that \(f_N\) is locally Lipschitz in \(y\), uniformly in rank. Thus \(f_N\) is a locally equibounded, equicontinuous family in \((\beta,y)\).

For intervals of length \(N^{-\alpha}\), \(0<\alpha<1\), the elementary Gaussian-sum estimate gives \(z_{N,J}(\beta)\asymp_I N|J|\), and its normalized logarithm vanishes. Equation (10) then provides the thermodynamic comparison of the actual interval free energy with the exact angular free energy at its center.

This comparison concerns free energies per \(N^2\). The exponent error before normalization is of order \(N^2\delta\), which need not vanish. It does not prove trace-norm closeness of the interval Gibbs state to a tensor product with a frozen angular Gibbs state.

## Global radial maximization

For \((\beta,s)\) in a compact positive rectangle, (4) gives a common compact interval \([a,A]\) containing every maximizer of

\[
\phi_N(\beta,s;y)=f_N(\beta,y)-\beta sy^2.
\]

To see this quantitatively, use \((1-e^{-x})^{-1}\le1+x^{-1}\) in (4). For \(\beta\in[\beta_0,\beta_1]\), \(s\in[s_0,s_1]\),

\[
\phi_N(\beta,s;y)
\le-\frac{39\beta_0}{16y^2}+8\beta_1y
+8\log2+9\log\left(1+\frac{16y^2}{25\beta_0}\right)
-\beta_0s_0y^2.
\tag{11}
\]

The right side tends to \(-\infty\) at both endpoints. The lower bound in (4), evaluated at \(y=1\), bounds \(m_N\) below uniformly. Hence all maxima lie in a common compact interval, and the same envelope supplies a uniform integrable majorant for \(e^{N^2(\phi_N-m_N)}\) outside it. Local continuity ensures that each maximum is attained.

Sliced Golden–Thompson applied directly to the exact decomposition (2), rather than to a positive angular comparison operator, gives

\[
Z_{N,\sqrt s}(\beta)
\le\frac N{\sqrt{\pi\beta}}
\int_0^\infty
\left(1-e^{-4N^2y^2/\beta}\right)
e^{N^2\phi_N(\beta,s;y)}\,dy.
\tag{12}
\]

The global lower bound on \(B_N\) justifies this semibounded operator-valued application, and (11) makes its right side finite. It is the same sliced heat inequality used in the earlier angular heat reduction, now retaining the full angular Hamiltonian. The integral after division by \(e^{N^2m_N}\) is uniformly bounded by (11), so

\[
p_N(\beta,s)\le m_N(\beta,s)
+C_{\mathcal C}\frac{\log(N+1)}{N^2}.
\tag{13}
\]

For the lower bound, choose a maximizer \(y_0\), a surrounding interval of length \(\delta\) inside a slightly enlarged common compact interval, and the product trial density consisting of its normalized radial Dirichlet ground state and the exact angular Gibbs density at \((\beta,y_0)\). The radial part is pure, so the trial entropy is exactly the angular Gibbs entropy. Equations (6)–(7) bound its angular energy variation by \(C_{\mathcal C}N^2\delta\), and the mass variation has the same order. Gibbs variationality yields

\[
\boxed{
p_N(\beta,s)
\ge m_N(\beta,s)
-C_{\mathcal C}\delta
-\frac{\beta\pi^2}{4N^4\delta^2}.
}
\tag{14}
\]

Take \(\delta=N^{-4/3}\), with a fixed multiplicative adjustment if needed inside the common compact interval. The two losses in (14) are both \(O_{\mathcal C}(N^{-4/3})\), proving (1).

The narrow interval in this variational trial has \(N\delta\to0\). It is not the interval mesh used for the actual trace-norm Gibbs localization, which requires \(N\delta\to\infty\). The trial needs only a subextensive radial confinement cost; it does not approximate the full Gibbs state in trace norm.

## Angular subsequence and radius response

Local equiboundedness and equicontinuity imply that every rank sequence has a subsequence along which

\[
f_N(\beta,y)\longrightarrow f(\beta,y)
\]

locally uniformly for \(\beta,y>0\). Along that same subsequence, (1) and the common compact maximizer bound prove local uniform convergence of the actual pressure on positive \((\beta,s)\) rectangles, with

\[
\boxed{
p(\beta,s)=\sup_{y>0}\{f(\beta,y)-\beta sy^2\}.
}
\tag{15}
\]

This identifies an actual subsequential pressure through a compact angular spectral family. It does not prove that different angular subsequences have the same limit.

At a fixed \((\beta,s)\), if the variational problem in (15) has a unique maximizing radius \(y_*(\beta,s)\), compactness and the elementary envelope argument give

\[
\partial_s p(\beta,s)=-\beta y_*(\beta,s)^2.
\]

The finite-rank functions are convex in \(s\), with \(\partial_s p_N=-\beta\langle w\rangle\). Convergence of convex secants at a differentiability point therefore implies, along the same subsequence,

\[
\boxed{
\langle w\rangle_{N,\beta,s}\longrightarrow y_*(\beta,s)^2,
\qquad
\frac{s\langle W\rangle_{N,\beta,s}}{N^2}
\longrightarrow s y_*(\beta,s)^2.
}
\tag{16}
\]

This radius conclusion uses pressure convexity, not an unbounded-observable transfer through trace norm. At a competing-radius transition, differentiability and the conclusion (16) need not follow from (15) alone.

The concrete remaining problem is the large-rank angular pressure \(f_N\), including its large-radius behavior and its temperature dependence. The bounds above establish compactness and an exact fixed-mass variational reduction; their constants deteriorate as the mass rectangle approaches zero. They do not supply the full-sequence angular limit, rule out competing radial maxima, or establish the signed temperature cancellation needed for regulator removal and the low-temperature coefficient.
