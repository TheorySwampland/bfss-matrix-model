# Quartic loss in complete Gibbs heat

## Finding

A fractional quartic loss is thermally tolerable at fixed positive mass: the actual full-singlet pressure is uniformly Lipschitz in that loss, with a constant independent of rank. It is not tolerable uniformly through mass removal. For every fixed loss \(0<u<1\), the complete singlet pressure of the weakened Hamiltonian exceeds the original pressure by order \(u^2/m^2\), already after taking rank envelopes first. This is an actual thermal countertest, rather than a worst-vector form objection.

The proof reuses the existing [finite-mass pressure estimate](../work/pressure-limit.md), [logarithmic physical pressure bound](../work/thermal-scaling.md), and exact [physical multiblock trial isometry](../work/physical-multiblock-dressing.md). It does not rebuild the physical chart, fermion dressing, or local rank map. The complete [entry](../ENTRY.md) and [problem](../input/problem.md) remain the objective. The weakened operator below is only a comparison model; its instability does not contradict the original BFSS claim.

The actual [slow Gibbs charge theorem](../work/complete-block-slow-charge.md) remains valid and is not reproved. Its distinction between a full projected heat estimate and individual charged child traces is retained below. No charged child is replaced by a singlet child.

## Actual interpolating operator

Use the original kinetic, quartic, Yukawa, and mass terms and put

\[
\begin{aligned}
H_N&=T_N+V_N+F_N,\qquad
M_m=\frac{Nm^2}{2}|X|^2,\qquad d=N^2-1,\\
K_{N,m}(u)&=T_N+(1-u)V_N+F_N+M_m
           =H_{N,m}-uV_N,\quad 0\le u<1,\\
Z_{N,m}^{(u)}(\beta)&=\operatorname{Tr}_{\rm singlet}e^{-\beta K_{N,m}(u)},
\qquad p_{N,m}^{(u)}(\beta)=N^{-2}\log Z_{N,m}^{(u)}(\beta).
\end{aligned}
\tag{1}
\]

Every trace in (1) is over the original complete gauge-singlet space, including all fermion occupations and both parities. There is no vacuum subtraction. On every compact interval \(0\le u\le u_0<1\), the regulated forms have the common domain of \(T_N+V_N+M_m\), with equivalent form norms. The established complete-Fock norm bound gives

\[
\|F_N(X)\|\le\sqrt{32Nd}\,|X|,
\qquad
K_{N,m}(u)\ge T_N+(1-u)V_N+\frac12M_m-\frac{32d}{m^2}.
\tag{2}
\]

Thus the actual positive-mass heat traces and first form moments are finite throughout this interval. Closed form perturbation and finite heat-energy moments justify the actual Gibbs interpolation identity

\[
\frac{\partial}{\partial u}p_{N,m}^{(u)}(\beta)
=\frac\beta{N^2}\langle V_N\rangle_{u,\beta,m}\ge0.
\tag{3}
\]

The expectation in (3) belongs to the genuine Gibbs state of \(K(u)\); it is not taken in a Gaussian reference or in the original endpoint state. One can obtain the derivative first on finite spectral compressions and then use the common relative form bound from (2) and heat moments to remove the compression. Equivalently, analytic form perturbation on a compact subinterval gives the same trace derivative.

## Fixed-mass pressure estimate

Define the existing pressure constants

\[
\begin{aligned}
c_m&=\frac{27}{4}+\frac{9m^2}{8},\\
B_m(\beta)&=\frac{32\beta}{m^2}+8\log2
-9\log\!\left[2\sinh\!\left(\frac{\beta m}{2\sqrt2}\right)\right],\\
U_m(\beta)&=\max\{0,B_m(\beta)\}.
\end{aligned}
\tag{4}
\]

The original oscillator heat upper bound still applies to \(K(u)\), since its remaining quartic coefficient is nonnegative. The same physical Gaussian singlet trial gives a lower pressure bound, since weakening its positive quartic expectation only lowers its energy. Hence, uniformly in \(N\) and \(0\le u\le u_0\),

\[
-\beta c_m\le p_{N,m}^{(u)}(\beta)\le U_m(\beta).
\tag{5}
\]

Convexity in inverse temperature, without any positivity assertion for \(K(u)\), now gives

\[
\frac{\langle K(u)\rangle}{N^2}
\le\frac2\beta\left[p_{N,m}^{(u)}(\beta/2)-p_{N,m}^{(u)}(\beta)\right]
\le\frac2\beta U_m(\beta/2)+2c_m.
\tag{6}
\]

Taking the actual Gibbs expectation in (2) and discarding only positive terms proves

\[
\frac{\langle V_N\rangle_{u,\beta,m}}{N^2}
\le\frac{2U_m(\beta/2)/\beta+2c_m+32/m^2}{1-u_0}.
\tag{7}
\]

Integrating (3) yields the unconditional same-temperature, same-mass estimate

\[
\boxed{\quad
0\le p_{N,m}^{(u)}(\beta)-p_{N,m}^{(0)}(\beta)
\le u\,L_{m,\beta,u_0},\qquad
L_{m,\beta,u_0}
=\frac{2U_m(\beta/2)+2\beta c_m+32\beta/m^2}{1-u_0}.
\quad}
\tag{8}
\]

It is uniform in every rank \(N\ge2\), and locally uniform in \(\beta>0\) at fixed positive \(m\). This proves that a fractional loss tending to zero is harmless for a fixed-mass normalized full-singlet pressure comparison. Its displayed constant deteriorates as \(m\downarrow0\).

## Charged child and Gauss bookkeeping

The lower trial bound in (5) belongs to the complete singlet trace. It cannot be inserted uniformly into the denominator of an arbitrary charged child trace. The following separate comparison is valid before any residual projection and keeps that distinction explicit.

For a partition \(N=\sum_a n_a\), let \(A_0\) be the complete slow Hamiltonian of the actual axial theorem at mass \(m\), and let \(V_{\rm int}\) be its block-diagonal quartic term. Put

\[
S_3=\sum_a n_a(n_a^2-1),\qquad
\Lambda_{N,\boldsymbol n,m}=\frac{16S_3}{Nm^2}.
\tag{9}
\]

Applying the complete-state Yukawa norm to the separate internal blocks and then Cauchy–Schwarz gives \(\|F_{\rm int}\|\le\sqrt{32S_3}\,|B|\). Thus \(M_m+F_{\rm int}\ge-\Lambda I\), on the same actual Dirichlet base. The exact decomposition proves

\[
A_u:=A_0-uV_{\rm int}
=(1-u)A_0+u(T_s+F_{\rm int}+M_m)
\ge(1-u)A_0-u\Lambda I.
\tag{10}
\]

This needs no positivity assumption for a charged child Hamiltonian. It holds with its entire fermion module and for arbitrary residual representations.

In particular, retain the actual nonnegative covariant fast form \(b_\theta(B)\) and total residual projector \(P\) of the complete-block charge theorem. The closed comparison operators

\[
\mathcal L_u=(A_u\otimes I_f)\dotplus M_{b_\theta}
\quad\text{on }P(\mathscr H_s\otimes\mathcal K_f)
\tag{11}
\]

satisfy \(\mathcal L_u\ge(1-u)\mathcal L_0-u\Lambda\), since the additional remainder \(uM_{b_\theta}\) is nonnegative. Min–max on that same invariant space gives

\[
\boxed{\quad
\operatorname{Tr}_{P}e^{-\beta\mathcal L_u}
\le e^{\beta u\Lambda}
\operatorname{Tr}_{P}e^{-(1-u)\beta\mathcal L_0}.
\quad}
\tag{12}
\]

There is no individual frozen fast commutation assumption or scalar replacement of the exact residual weight in (12). If instead one has an internally independent fast reference and its established Gauss representation sum, the same comparison holds separately for every complete child multiplicity trace at time \((1-u)\beta\); its original nonnegative fast representation multiplicities can then be summed unchanged. No representation dimension is removed. The full-singlet fixed-temperature Lipschitz constant (8) is not asserted uniformly for each charged multiplicity space.

The form step (10) is included only to keep the actual charged comparator available. The new test below addresses whether replacing that time change or quartic loss by a mass-uniform scalar pressure error could succeed.

## Physical two-block countertest

Fix \(0<u<1\). For every \(N\), take

\[
n=\lfloor N/2\rfloor,\qquad \ell=N-n,\qquad q=n\ell,\qquad
d_s=n^2+\ell^2-1.
\tag{13}
\]

Use the established physical multiblock isometry with exactly two blocks, slow Gaussian frequency \(w=1\), and fixed center separation \(R\ge R_0(1)\). Choose any normalized invariant slow fermion vector in its full allowed module. This gives an actual normalized \(SU(N)\)-singlet form-domain vector \(\Psi_{N,R}\), with all nine slow coordinates and the actual gauge Jacobian and orbital kinetic energy already handled by that theorem. Its physical massless energy obeys

\[
\begin{aligned}
\langle H_N\rangle_{\Psi_{N,R}}
&\le E_G(N,n,\ell,1)+\frac{C_{\rm phys}N^2}{R^3}+o_R(N^2),\\
E_G(N,n,\ell,1)
&=\frac{9d_s}{4}+\frac9N\bigl[n(n^2-1)+\ell(\ell^2-1)\bigr],\\
\frac{E_G(N,n,\ell,1)}{N^2}&\longrightarrow\frac{27}{8}.
\end{aligned}
\tag{14}
\]

The constant \(C_{\rm phys}\) is numerical, absorbing the fixed two-block and \(w=1\) factors from the existing theorem. The limit in (14) is taken with \(R\) fixed. No uniformity of \(o_R\) as \(R\to\infty\) will be used.

Only two scalar multiplication expectations need to be extracted from that existing isometry. In its axial slice, \(X_1=D=q_{\rm cen}+A_1\), with center values \(-\ell R/N\) and \(nR/N\). The complex cross frequency is

\[
\Omega Z=D_2Z-ZD_1,
\quad \operatorname{Tr}_{\mathbb C}\Omega
=qR+n\operatorname{Tr}A_1^{(\ell)}
-\ell\operatorname{Tr}A_1^{(n)},\qquad
\Omega\ge\frac34R.
\tag{15}
\]

The physical associated-bundle isometry removes the partial Vandermonde from scalar multiplication expectations. Its two fermion dressing operators are pointwise unitary. Therefore the scalar density is exactly the source's normalized even-cutoff slow Gaussian times the conditional fast Gaussian, for every chosen slow fermion label.

The axial cross part of the original quartic potential is a positive part of \(V_N\): diagonal and off-diagonal commutators are Hilbert–Schmidt orthogonal. In each of eight transverse directions the conditional Gaussian has real covariance \((2N\Omega)^{-1}\), so its axial potential expectation is \(\tfrac14\operatorname{Tr}_{\mathbb R}\Omega\). Since \(\operatorname{Tr}_{\mathbb R}\Omega=2\operatorname{Tr}_{\mathbb C}\Omega\), and the normalized slow cutoff is even in \(A_1\),

\[
\boxed{\quad
\langle V_N\rangle_{\Psi_{N,R}}
\ge\langle V_{\rm axial}\rangle
=4\,\mathbb E\operatorname{Tr}_{\mathbb C}\Omega
=4qR.
\quad}
\tag{16}
\]

This identity requires no change to the bosonic covariance or the fermion dressing. All remaining quartic terms are retained through their nonnegativity.

For the regulator, the center radius is \(|q_{\rm cen}|^2=qR^2/N\), and its cross term with \(A_1\) has zero even-cutoff mean. The original Gaussian tail estimate gives \(\mathbb E|A|^2=9d_s/(2N)+o_R(N)\). The conditional fast radius satisfies

\[
\mathbb E(|Y|^2\mid A_1)
=\frac8N\operatorname{Tr}_{\mathbb C}\Omega^{-1}
\le\frac{32q}{3NR}.
\tag{17}
\]

Consequently, at fixed \(m,R>0\),

\[
\limsup_{N\to\infty}\frac{\langle M_m\rangle_{\Psi_{N,R}}}{N^2}
\le\frac{m^2R^2}{8}+\frac{9m^2}{8}+\frac{4m^2}{3R}.
\tag{18}
\]

All scalar moments are finite in the original physical form domain. The existing invariant smooth approximation therefore places these vectors in the common comparison form domain for \(K(u)\). Selecting one admissible singlet trial vector to lower-bound a full heat trace does not replace that trace by a restricted fermion sector.

Combining (14), (16), and (18) gives the complete physical trial bound

\[
\limsup_{N\to\infty}\frac{\langle K_{N,m}(u)\rangle_{\Psi_{N,R}}}{N^2}
\le\frac{27}{8}+\frac{C_{\rm phys}}{R^3}
-uR+\frac{m^2R^2}{8}+\frac{9m^2}{8}+\frac{4m^2}{3R}.
\tag{19}
\]

At every fixed small positive mass choose \(R=4u/m^2\), which eventually exceeds \(R_0(1)\). Rank is still sent to infinity first, with this \(m\)-dependent value of \(R\) fixed. The result is

\[
\boxed{\quad
\limsup_{N\to\infty}\frac{\inf\sigma K_{N,m}(u)}{N^2}
\le-\frac{2u^2}{m^2}+\frac{27}{8}+\frac{9m^2}{8}
+\frac{m^4}{3u}+\frac{C_{\rm phys}m^6}{64u^3}.
\quad}
\tag{20}
\]

The same bound holds for the trial energy in (19). It proves a macroscopic negative well in the comparison Hamiltonian. It uses the original oscillator covariance; optimizing that covariance could improve the constant but is unnecessary for this countertest.

## Actual rank-first pressure gap

Spectral Jensen on \(\Psi_{N,R}\) gives \(p_{N,m}^{(u)}(\beta)\ge-\beta\langle K(u)\rangle/N^2\). Thus (19)–(20), without assuming any rank limit exists, imply

\[
\liminf_{N\to\infty}p_{N,m}^{(u)}(\beta)
\ge\frac{2\beta u^2}{m^2}
-\beta\left[\frac{27}{8}+\frac{9m^2}{8}
+\frac{m^4}{3u}+\frac{C_{\rm phys}m^6}{64u^3}\right].
\tag{21}
\]

The existing original-pressure estimate is uniform in rank and logarithmic in \(1/m\): for small \(m\),

\[
-\beta c_m\le p_{N,m}^{(0)}(\beta)
\le C_\beta+\frac{27}{2}\log\frac1m.
\tag{22}
\]

It follows that

\[
\boxed{\quad
\liminf_{m\downarrow0}m^2
\liminf_{N\to\infty}
\left[p_{N,m}^{(u)}(\beta)-p_{N,m}^{(0)}(\beta)\right]
\ge2\beta u^2>0.
\quad}
\tag{23}
\]

This is a decisive failure of any mass-uniform scalar pressure tolerance for a fixed fractional quartic loss, in precisely the rank-before-mass order. It is stronger than the previously known fixed-rank noncoercive valley vectors because the negative well and its thermal contribution are of order \(N^2\).

For completeness, the matching scale has an elementary upper bound on the same physical full-singlet space. The established positivity of the original \(H_N\) and the complete-Fock norm give

\[
\begin{aligned}
K(u)&=(1-u)H_N+uT_N+uF_N+M_m
\ge-\frac{16u^2d}{m^2},\\
K(u)&\ge uT_N+\frac12M_m-\frac{32u^2d}{m^2}.
\end{aligned}
\tag{24}
\]

The last oscillator has frequency \(m\sqrt{u/2}\). Min–max and the full scalar oscillator trace therefore show

\[
p_{N,m}^{(u)}(\beta)
\le\frac d{N^2}\left\{
\frac{32\beta u^2}{m^2}+8\log2
-9\log\!\left[2\sinh\!\left(\frac{\beta m\sqrt u}{2\sqrt2}\right)\right]
\right\}.
\tag{25}
\]

Together, (21)–(25) locate the pressure-gap scale between positive numerical multiples of \(u^2/m^2\), at every fixed \(u\in(0,1)\) and fixed \(\beta>0\):

\[
2\beta u^2
\le\liminf_{m\downarrow0}m^2\liminf_N(p^{(u)}-p^{(0)})
\le\limsup_{m\downarrow0}m^2\limsup_N(p^{(u)}-p^{(0)})
\le32\beta u^2.
\tag{26}
\]

Only rank envelopes occur. No existence of the first full-sequence pressure or energy limit has been inserted into this argument.

## Critical ground-energy scale

The same existing multiblock isometry gives a compact refinement when the loss itself depends on mass. Write

\[
g_N^{(u)}(m)=N^{-2}\inf\sigma K_{N,m}(u),
\qquad g_+^{(u)}(m)=\limsup_{N\to\infty}g_N^{(u)}(m).
\tag{27}
\]

Fix an integer \(K\ge2\), take block ranks differing by at most one, and use the source's slow frequency \(w_K=2K^{-1/3}\) and equally spaced centers at distance \(R\). Rounding the block ranks preserves the full \(N\to\infty\) limit of their fractions; no divisibility subsequence is needed. The scalar calculation in (16) applies to every block pair. The exact finite sums of distances and squared centered positions give

\[
\begin{aligned}
\lim_{N\to\infty}\frac{E_G(N,\boldsymbol n,w_K)}{N^2}
&=\frac{27}{4K^{4/3}},\\
\lim_{N\to\infty}\frac{\langle V_{\rm axial}\rangle}{N^2}
&=\frac{2R(K^2-1)}{3K},\\
\lim_{N\to\infty}\frac{\langle M_{\rm center}\rangle}{N^2}
&=\frac{m^2R^2(K^2-1)}{24}.
\end{aligned}
\tag{28}
\]

Here \(\sum_{a<b}(b-a)=K(K^2-1)/6\) and \(K^{-1}\sum_a(a-(K+1)/2)^2=(K^2-1)/12\). The physical remainder is \(O_K(R^{-3})\), and the remaining regulator contribution is \(O_K(m^2+m^2/R)\). The source is used only at each fixed \(K,w_K,R\) before taking rank to infinity.

If \(u=u(m)\) obeys \(u(m)/m\to c\in(0,\infty)\), choose \(R=8u/(m^2K)\). For each fixed \(K\), \(R\to\infty\) as mass decreases, so all the stated remainders vanish. Optimizing the two leading scalar terms in (28), then letting \(K\to\infty\) after the mass envelope, proves

\[
\boxed{\quad
\limsup_{m\downarrow0}g_+^{(u(m))}(m)
\le\frac{27}{4K^{4/3}}-\frac83c^2(1-K^{-2})
\quad\text{for every fixed }K\ge2,
\qquad
\limsup_{m\downarrow0}g_+^{(u(m))}(m)\le-\frac83c^2.
\quad}
\tag{29}
\]

In the opposite regime \(u(m)=o(m)\), equation (24), the form order \(K(u)\le H_{N,m}\), and the existing [uniformly vanishing original ground bound](../work/smooth-frequency-bound.md), equation (12), give the stronger all-rank statement

\[
-16\frac{u(m)^2}{m^2}\le g_N^{(u(m))}(m)\le g_N^{(0)}(m),
\qquad
\boxed{\lim_{m\downarrow0}\sup_{N\ge2}|g_N^{(u(m))}(m)|=0.}
\tag{30}
\]

If instead \(u(m)/m\to\infty\), the two-block bound (20) already yields \(g_+^{(u(m))}(m)\to-\infty\). These statements identify the critical scale \(u\sim m\) for the artificial ground well. They do not assert a nonzero thermal pressure gap at \(u=cm\): the original finite-temperature pressure is not known to have a finite mass-removal limit, and the fixed-loss argument (23) alone does not supply that conclusion.

## Research consequence

The bounded attempt answers the proposed mechanism in two regimes. Actual Gibbs interpolation does absorb a vanishing quartic loss at fixed positive mass, with the explicit same-temperature bound (8). The complete Gauss comparator and every charged child remain available through (10)–(12), although their charged normalized constants are not supplied by the full-singlet trial argument.

For mass removal, a fixed fractional loss creates an artificial macroscopic negative well and a genuine full-pressure increase. Thermal averaging does not remove it: the lower bound (23) comes from an actual physical singlet family inside the complete trace. The ground-energy refinement proves the critical scale directly: \(u=o(m)\) preserves a uniformly vanishing ground density, \(u/m\to c>0\) creates a strictly negative planar ground envelope, and \(u/m\to\infty\) drives that envelope to minus infinity. These statements do not by themselves control the remaining heat ratio when both parameters vary. The conservative fixed-mass Lipschitz bound has its own larger deterioration.

Thus the proposed route can repair a fixed-mass comparison step, but cannot carry a fixed quartic fraction through the prescribed mass removal. A pressure tolerance claimed uniformly for every charged child representation must include its trivial representation, where the countertest already applies; this observation does not replace a charged child trace by a singlet trace in the actual Gauss sum. The result does not close the charged-child comparison, construct a new rank map, prove the first full-sequence limit, or decide the original low-temperature coefficient. No additional abstract sufficient criterion or new construction tree is introduced.

## Review status

The [complete independent review](quartic-loss-gibbs-review19.md) passes all thirty numbered displays and the full prose: actual Gibbs differentiation, fixed-mass pressure constant, charged and total-Gauss comparison, physical trial and domain, exact quartic and regulator expectations, rank-first pressure gap, companion upper scale, and critical ground-energy limit. The research lead also read the complete assembled source and its physical and thermal dependencies. No mathematical correction remains. This bounded probe changes no canonical source, status, journal, or commit.
