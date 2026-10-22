# Scalar mass Laplace representation

The exact ordinary singlet partition function is a Laplace transform of a positive measure in the squared scalar mass. This follows from Stahl's theorem after a finite-dimensional approximation that retains the gauge projection and all fermions. The resulting auxiliary scalar law gives a complete moment-positivity hierarchy, preserves relative entropy along the Gibbs mass family, and has exponentially tight \(N^2\)-scaled laws at every fixed positive anchor mass. It does not yet give a comparison between ranks. Explicit examples below show why these properties and agreement at large mass do not force a full-sequence planar limit, or a positive joint energy–mass representation.

The [entry](../ENTRY.md), [input authority](../input/README.md), and [problem](../input/21-bfss-low-temperature-energy.md) were read in full. This is a direct deduction for the prescribed Hamiltonian, with no vacuum subtraction, supertrace, or fermion phase replacement. The Markdown style skill was applied. The new deductions have not undergone independent review.

## Applicable theorem

[Herbert R. Stahl, *Proof of the BMV Conjecture*, arXiv:1107.4875v3, 2012-08-17, Theorem 1, p. 3](https://arxiv.org/pdf/1107.4875v3) proves that, for finite Hermitian matrices \(A,B\) with \(B\ge0\), the function \(t\mapsto\operatorname{Tr}e^{A-tB}\) is the Laplace transform of a unique positive measure on \([0,\infty)\). Only that finite-dimensional statement is imported; the extension needed here is proved below.

The hypotheses differ from those of the matrix-law limit theorems previously considered. For example, [Dabrowski's convex-functional Laplace principle, arXiv:1604.06420v2](https://arxiv.org/abs/1604.06420v2) requires a convex subquadratic functional with additional regularity, while [Jekel's convex Gibbs-law theorem, arXiv:1805.08814v2](https://arxiv.org/abs/1805.08814v2) requires uniformly convex and semiconcave potentials. The scalar-regulated BFSS quartic is not globally convex for any finite mass: the old [two-generator slice](../../bfss-low-temperature-energy/work/planar-existence.md#why-a-direct-convexity-route-fails) has Hessian eigenvalue \(N(m^2-2R^2)\). Stahl's matrix theorem imposes no such condition on \(A\). Applying it does not import a large-\(N\) theorem from those other settings.

## Exact positive measure

Fix \(N\ge2\) and \(\beta>0\), suppress these indices temporarily, and write

\[
W=\frac N2\sum_I\operatorname{Tr}X_I^2,\qquad
H(s)=H_N+sW,\qquad
Z(s)=\operatorname{Tr}_{\mathrm{singlet}}e^{-\beta H(s)},
\qquad s>0.
\tag{1}
\]

Thus \(s=m^2\), and \(W\ge0\). Every \(Z(s)\) is finite. The finite-mass form theory and pressure bounds used here are recorded in the old [pressure note](../../bfss-low-temperature-energy/work/pressure-limit.md).

**Proposition.** There is a unique positive locally finite Borel measure \(\nu_{N,\beta}\) on \([0,\infty)\) such that

\[
Z(s)=\int_0^\infty e^{-sy}\,\nu_{N,\beta}(dy),
\qquad s>0.
\tag{2}
\]

Its total mass need not be finite. For each \(\sigma>0\), the tilted measure \(e^{-\sigma y}\nu_{N,\beta}(dy)\) is finite with mass \(Z(\sigma)\). The variable \(y\) in (2) is a BMV auxiliary variable. It is not asserted to be an eigenvalue measurement of \(\beta W\).

**Proof.** Let \(P_L\) be the full-singlet projection onto total bosonic frequency-one oscillator occupation at most \(L\), with every compatible fermion state retained. The union of these Hermite spaces is a form core for every \(H(s)\), \(s>0\). The old [Galerkin construction](../../bfss-low-temperature-energy/work/planar-variational-route.md#finite-compression) supplies precisely these compressions; no uniform-in-rank approximation is required for this step. Set

\[
H_L(s)=P_LH(s)P_L\big|_{\operatorname{ran}P_L},\qquad
Z_L(s)=\operatorname{Tr}_{\operatorname{ran}P_L}e^{-\beta H_L(s)}.
\tag{3}
\]

For fixed \(s>0\), nested min–max approximation gives \(Z_L(s)\uparrow Z(s)\). More explicitly, every fixed ordered Ritz eigenvalue decreases to the corresponding eigenvalue of \(H(s)\). Compression bounds \(Z_L(s)\le Z(s)\), and convergence of each finite initial eigenvalue sum gives the reverse limiting inequality.

Fix an anchor \(\sigma>0\). Apply Stahl's theorem with

\[
A_L=-\beta H_L(\sigma),\qquad B_L=\beta P_LWP_L\ge0.
\]

There is a positive finite measure \(\mu_{L,\sigma}\) satisfying

\[
Z_L(\sigma+t)=\int e^{-ty}\,\mu_{L,\sigma}(dy),
\qquad t\ge0,
\qquad \mu_{L,\sigma}([0,\infty))=Z_L(\sigma).
\tag{4}
\]

These measures are tight. Indeed,

\[
\mu_{L,\sigma}([R,\infty))
\le\frac{Z_L(\sigma)-Z_L(\sigma+1/R)}{1-e^{-1}}.
\tag{5}
\]

For every fixed \(R\), the numerator converges to \(Z(\sigma)-Z(\sigma+1/R)\). This tends to zero as \(R\to\infty\), by continuity of the finite-mass heat trace. Therefore the measures with sufficiently large \(L\) have uniformly small tails; finitely many initial measures can then be included by enlarging \(R\). Their total masses also converge. Every weak limit consequently has transform \(Z(\sigma+t)\), including its value at \(t=0\). Uniqueness of the Laplace transform identifies a single finite measure \(\mu_\sigma\).

For \(\sigma'>\sigma\), transform uniqueness gives

\[
\mu_{\sigma'}(dy)=e^{-(\sigma'-\sigma)y}\mu_\sigma(dy).
\tag{6}
\]

Hence \(\nu(dy)=e^{\sigma y}\mu_\sigma(dy)\) is independent of the anchor. To evaluate its transform at any prescribed \(s>0\), choose an anchor \(0<\sigma<s\) in (4). This proves (2). The same anchoring argument proves uniqueness among measures with all positive exponential tilts finite. Local finiteness follows from \(\nu([0,R])\le e^{\sigma R}Z(\sigma)\). No trace at \(s=0\) was used. \(\square\)

## Response hierarchy

The representation makes \(Z\) completely monotone on \((0,\infty)\):

\[
(-1)^k Z^{(k)}(s)=\int y^k e^{-sy}\nu(dy)\ge0,
\qquad k\ge0.
\tag{7}
\]

All these moments are finite because \(y^k e^{-sy}\le C_{k,s}e^{-sy/2}\). Differentiation under the integral also gives a holomorphic extension to \(\operatorname{Re}s>0\), with

\[
|Z(s+it)|\le Z(s),\qquad s>0.
\tag{8}
\]

Equation (8) is not a zero-free estimate for \(Z\), and supplies no uniform holomorphic domain for \(N^{-2}\log Z\).

Define the probability law

\[
\mathbb P_s(dy)=\frac{e^{-sy}\nu(dy)}{Z(s)},\qquad
\mu_k(s)=\mathbb E_sY^k
=\frac{(-1)^kZ^{(k)}(s)}{Z(s)}.
\tag{9}
\]

For every finite \(r\), both Hankel matrices

\[
[\mu_{i+j}(s)]_{i,j=0}^r\succeq0,
\qquad
[\mu_{i+j+1}(s)]_{i,j=0}^r\succeq0
\tag{10}
\]

are positive: their quadratic forms are \(\mathbb E_s|p(Y)|^2\) and \(\mathbb E_sY|p(Y)|^2\). Thus, for example, \(\mu_2\mu_4\ge\mu_3^2\) and \(\mu_1\mu_3\ge\mu_2^2\). These are constraints on the exact trace derivatives beyond log-convexity of \(Z\).

A derivative-free form is available. For \(u_i\ge0\) and \(h>0\),

\[
[Z(s+u_i+u_j)]_{i,j}\succeq0,
\qquad
[Z(s+u_i+u_j)-Z(s+h+u_i+u_j)]_{i,j}\succeq0.
\tag{11}
\]

The representing integrands are respectively the Gram weights \(e^{-sy}\) and \(e^{-sy}(1-e^{-hy})\). Higher forward differences obey

\[
(-1)^k\Delta_h^kZ(s)=\int e^{-sy}(1-e^{-hy})^k\nu(dy)\ge0.
\tag{12}
\]

The first moment agrees with the actual regulator response:

\[
\mathbb E_sY=-\partial_s\log Z(s)
=\beta\langle W\rangle_s.
\tag{13}
\]

Higher moments must not be replaced by ordinary moments of \(\beta W\). Already the second moment is the imaginary-time ordered quantity

\[
\mathbb E_sY^2
=\beta^2\int_0^1
\operatorname{Tr}\!\left(\rho_s^{1-v}W\rho_s^vW\right)dv,
\qquad
\rho_s=Z(s)^{-1}e^{-\beta H(s)}.
\tag{14}
\]

Here the unbounded insertions can be read as the positive Duhamel form obtained from the finite-dimensional compressions. The finite positive-mass analytic form family justifies the trace derivative, and (7) bounds the resulting moment. In general (14) differs from \(\beta^2\operatorname{Tr}(\rho_sW^2)\). The analogous distinction applies to every higher derivative.

## Relative entropy identity

For every \(s,r>0\), the auxiliary laws and the quantum Gibbs states have the same pairwise relative entropy:

\[
\begin{aligned}
D(\mathbb P_s\Vert\mathbb P_r)
&=(r-s)\mathbb E_sY+\log Z(r)-\log Z(s)\\
&=\beta(r-s)\langle W\rangle_s+\log Z(r)-\log Z(s)\\
&=D(\rho_s\Vert\rho_r).
\end{aligned}
\tag{15}
\]

The first equality follows by taking the logarithm of the two densities in (9). For the last equality, use \(\log\rho_s=-\beta H(s)-\log Z(s)\) and the form identity \(H(r)-H(s)=(r-s)W\). The expectations are finite because \(sW\le H(s)\) on singlets and the positive-mass Gibbs energy is finite.

Equation (15) realizes the entire one-parameter Gibbs curve as a classical exponential family with the same relative-entropy distances. It asserts no quantum channel taking \(\rho_s\) to \(\mathbb P_s\), no recovery channel in the other direction, and no equality of all quantum observables. In particular, (15) does not identify \(Y\) with a measurement outcome of \(\beta W\).

## Rank-scale tightness

Fix \(\beta>0\) and an anchor \(\sigma>0\). Let \(n=N^2\), restore the rank index, and let \(\widehat{\mathbb P}_{N,\sigma}\) be the law of \(U=Y/n\) under (9). The old [fixed-mass pressure bounds](../../bfss-low-temperature-energy/work/pressure-limit.md#bound-at-fixed-mass) give finite upper and lower bounds for

\[
p_N(s)=\frac1{N^2}\log Z_{N,\beta}(s)
\tag{16}
\]

at every \(s>0\), uniformly in \(N\ge2\). For every \(0<a<\sigma\),

\[
\mathbb E_{N,\sigma}e^{(\sigma-a)Y}
=\frac{Z_N(a)}{Z_N(\sigma)}
\le e^{C_{a,\sigma,\beta}N^2}.
\tag{17}
\]

Therefore

\[
\widehat{\mathbb P}_{N,\sigma}([L,\infty))
\le\exp\!\left\{N^2[C_{a,\sigma,\beta}-(\sigma-a)L]\right\}.
\tag{18}
\]

This proves exponential tightness at speed \(N^2\), not merely tightness of the first response moment.

**Subsequential large-deviation statement.** Every rank sequence has a subsequence on which \(p_N(\sigma)\) converges and the measures \(\widehat{\mathbb P}_{N,\sigma}\) satisfy a full large-deviation principle at speed \(N^2\) with a good rate function \(I_\sigma:[0,\infty)\to[0,\infty]\).

A short proof avoids importing a stronger large-deviation theorem for matrix paths. First extract convergence of the bounded anchor pressure. For a countable base \(\mathcal B\) of open intervals in \([0,\infty)\), extract a further diagonal subsequence on which every

\[
\ell(B)=\lim_N N^{-2}\log\widehat{\mathbb P}_{N,\sigma}(B)
\in[-\infty,0],\qquad B\in\mathcal B,
\]

exists. Define \(I_\sigma(u)=\sup_{B\ni u}[-\ell(B)]\). It is lower semicontinuous, because each set \(\{I_\sigma>c\}\) is a union of base intervals. For an open set, inclusion of a base interval around any of its points gives the large-deviation lower bound. For a compact set, select at each point a base interval whose \(-\ell\) is within \(\varepsilon\) of the rate there, and take a finite subcover; the logarithm of the finite sum gives the upper bound. The same argument handles infinite rate by taking an arbitrary finite threshold. Equation (18) upgrades the compact upper bound to every closed set and makes each rate sublevel compact. It also gives \(\inf I_\sigma=0\).

On this same subsequence, the pressure converges at every positive mass, with

\[
p(s)=p(\sigma)+
\sup_{u\ge0}\{(\sigma-s)u-I_\sigma(u)\},
\qquad s>0.
\tag{19}
\]

For completeness, apply the finite-grid Laplace bound on \([0,L]\) to the established scalar large-deviation principle. If \(s\ge\sigma\), the exponential weight is bounded above and (18) removes the tail. If \(s<\sigma\), choose \(0<a<s\); then

\[
\begin{aligned}
\mathbb E_{N,\sigma}
\left[e^{(\sigma-s)Y}\mathbf1_{\{Y>N^2L\}}\right]
&\le e^{-(s-a)N^2L}
\mathbb E_{N,\sigma}e^{(\sigma-a)Y}\\
&\le e^{N^2[C_{a,\sigma,\beta}-(s-a)L]}.
\end{aligned}
\tag{20}
\]

This proves the unbounded-tilt tail condition directly and establishes (19). The rate function and anchor value may depend on the extracted rank subsequence. The law concerns the BMV variable \(U\), not the measured coordinate radius. Neither tightness nor the representation proves that different subsequences select the same variational value.

## Large-mass boundary value

There is a useful new bound on all rank subsequences at the opposite, large-mass end. Put \(d=N^2-1\), let \(M_N\) be the fermion-singlet multiplicity, and let \(Q_m\) be the total mass-\(N\), frequency-\(m\) bosonic occupation operator. Write the Yukawa term as \(F=\sum_Ax_AB_A\). The old [color Casimir bound](../../bfss-low-temperature-energy/work/gram-entropy.md#color-casimir-bound) gives

\[
\sum_A B_A^2\preceq240Nd\,1.
\tag{21}
\]

With \(x_A=(a_A+a_A^\dagger)/\sqrt{2Nm}\), completing annihilation squares yields, for \(0<\varepsilon<1\),

\[
\begin{aligned}
H_{N,m}
&=mQ_m+\frac92dm+V+
\frac1{\sqrt{2Nm}}\sum_A(a_A+a_A^\dagger)B_A\\
&\ge(1-\varepsilon)mQ_m+\frac92dm
-\frac1{2N\varepsilon m^2}\sum_AB_A^2\\
&\ge(1-\varepsilon)mQ_m+\frac92dm
-\frac{120d}{\varepsilon m^2}.
\end{aligned}
\tag{22}
\]

Indeed, the discarded positive sum is \(\varepsilon m\sum_A(a_A+cB_A)^\dagger(a_A+cB_A)\), with \(c=(\varepsilon m\sqrt{2Nm})^{-1}\), together with \(V\ge0\). The \(B_A\) commute with the bosonic annihilation operators; they need not commute with one another. Equation (22) retains the exact oscillator zero-point term.

The exact singlet oscillator character in the old [cutoff rank note](../../bfss-low-temperature-energy/work/cutoff-rank-comparison.md#reference-entropy) obeys

\[
\mathcal D_N(q)
=\int\frac{\det(1+\operatorname{Ad}U)^8}
{\det(1-q\operatorname{Ad}U)^9}\,dU
\le M_N(1-q)^{-9d},\qquad0\le q<1.
\tag{23}
\]

The fermion numerator is nonnegative; every adjoint eigenvalue has modulus one, and paired complex eigenvalues make the boson denominator positive with each modulus at least \(1-q\). Its value at \(q=0\) integrates to \(M_N\). Min–max comparison in (22) therefore bounds the actual singlet trace above. For the lower bound, compress to the frequency-\(m\) bosonic vacuum tensored with all fermion singlets. Oddness makes the Yukawa compression zero, and Gaussian contraction gives the scalar compressed energy \(9dm/2+9d/m^2\). Thus

\[
\begin{aligned}
-\frac{9\beta d}{m^2N^2}
\le{}&p_N(m^2)+\frac{9\beta md}{2N^2}
-\frac{\log M_N}{N^2}\\
\le{}&\frac{120\beta d}{\varepsilon m^2N^2}
-\frac{9d}{N^2}\log(1-e^{-\beta(1-\varepsilon)m}).
\end{aligned}
\tag{24}
\]

The old [reference-entropy theorem](../../bfss-low-temperature-energy/work/cutoff-rank-comparison.md#exact-result) proves \(N^{-2}\log M_N\to s_F\). Taking \(\varepsilon=1/2\), the upper and lower rank envelopes consequently share

\[
p^\pm(m^2)+\frac92\beta m=s_F+O_\beta(m^{-2}),
\qquad m\to\infty.
\tag{25}
\]

The displayed linear term only describes the bound; it is not subtracted from the Hamiltonian or the energy in the problem. Equation (25) is an asymptotic boundary condition on every possible planar branch. It proves neither branch uniqueness at any fixed mass nor continuation to small mass.

## Failure of rank uniqueness from positivity alone

Agreement of large-mass branches, complete monotonicity, and adjacent-rank continuity do not force a rank limit. The following example isolates the missing implication; it is not a BFSS counterexample.

Let \(n=N^2\), \(c_N=2+\tfrac12\sin(\log N)\), and \(D_N=\lfloor e^{nc_N}\rfloor\). On \(\mathbb C\oplus\mathbb C^{D_N}\), take the commuting positive operators

\[
A_N=0\oplus n1_{D_N},\qquad
B_N=0\oplus n1_{D_N}.
\]

At \(\beta=1\),

\[
Z_N^{\mathrm{ex}}(s)=1+D_Ne^{-n(1+s)},\qquad
\frac1n\log Z_N^{\mathrm{ex}}(s)
=\max\{0,1-s+\tfrac12\sin(\log N)\}+O(n^{-1}).
\tag{26}
\]

Every trace is a positive two-atom Laplace transform, is analytic in \(s\), and satisfies the full hierarchy (7)–(12). For every \(s\ge3/2\), the normalized pressure converges to zero along the full sequence. For every \(0<s<1/2\), it has no rank limit. Yet adjacent pressures differ by \(O(N^{-1})\), and a bound proportional to \(|\log(M/N)|+O(N^{-2}+M^{-2})\) holds between arbitrary ranks.

Tensoring this example with \(9N^2\) independent scalar oscillators of frequency \(\sqrt s\) adds the same convergent pressure \(-9\log[2\sinh(\sqrt s/2)]\) to every rank. The large-mass pressure then has a common oscillator boundary asymptotic, while nonconvergence at small positive \(s\) remains. Thus neither the unbounded bosonic setting nor a common large-mass oscillator term repairs the missing implication.

Finite-rank analytic continuation is also insufficient: zeros of the trace may approach the positive real axis as rank grows, so the normalized logarithms need not form a holomorphic normal family on a common neighborhood. In (26), for example, the zeros obey \(s=c_N-1+o(1)+i(2k+1)\pi/n\). A theorem extending pressure uniqueness from large mass would need an additional uniform condition excluding such behavior or directly controlling the new branch.

## Failure of a general joint positive law

The natural affine thermodynamic variables are \(\beta\) and \(\eta=\beta s\), since

\[
Z(\beta,s)=\operatorname{Tr}e^{-\beta H_N-\eta W}.
\]

Even for positive finite matrices, the one-parameter BMV theorem does not imply a single positive measure representing this trace jointly in \((\beta,\eta)\). This is stronger than observing that the untransformed variables \((\beta,s)\) already contain the product \(\beta s\).

Take

\[
P=\begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad
Q=\frac12\begin{pmatrix}1&1\\1&1\end{pmatrix},\qquad
F(x,y)=\operatorname{Tr}e^{-xP-yQ}.
\tag{27}
\]

Suppose \(F(x,y)=\int e^{-xa-yb}\,\zeta(da,db)\) for a positive measure on \([0,\infty)^2\). The two marginals would both be \(\delta_0+\delta_1\), because \(F(x,0)=1+e^{-x}\) and \(F(0,y)=1+e^{-y}\). Therefore \(\zeta\) would be supported on \(\{0,1\}^2\). Its mixed first moment would be

\[
\int ab\,d\zeta=\partial_x\partial_yF(0,0)
=\operatorname{Tr}(PQ)=\frac12.
\]

On this support \(a^2b^2=ab\), so a positive joint representation would force \(\partial_x^2\partial_y^2F(0,0)=1/2\). Direct expansion instead gives

\[
\begin{aligned}
\partial_x^2\partial_y^2F(0,0)
&=\frac16\sum_{\substack{\text{words with two }P\\\text{and two }Q}}
\operatorname{Tr}(\text{word})\\
&=\frac16\left[4\operatorname{Tr}(PQ)
+2\operatorname{Tr}((PQ)^2)\right]
=\frac5{12}.
\end{aligned}
\tag{28}
\]

This contradiction proves that no such joint measure exists. Every fixed-\(x\) or fixed-\(y\) slice still satisfies Stahl's theorem. The example does not prove failure of a joint representation for the particular BFSS operator; it proves that such a representation is not a consequence of the one-parameter theorem or positivity of the two operators. The \(\beta\)-dependence of \(\nu_{N,\beta}\) in (2) cannot be discarded when studying the energy.

## Remaining input

The positive auxiliary law gives an exact scalar formulation of regulator transport, including moment constraints and the large-deviation variational expression (19) along subsequences. A useful next statement would compare these laws, or their variational values, between ranks while respecting \(g_N^2N=1\) and the full singlet projection. No convolution, tensor-product, or stochastic-order relation between \(\nu_{N,\beta}\) and smaller-rank measures follows from Stahl's theorem.

The old [block-scaling and projection calculations](../../bfss-low-temperature-energy/work/planar-existence.md) explain why ordinary thermodynamic subadditivity does not supply that comparison: block dilation changes temperature and mass, transverse degrees of freedom remain extensive, and gauge projection can have an extensive entropy cost. The current result does not remove those facts. Fixed-positive-mass full-sequence energy convergence, scalar-mass removal, and the exact low-temperature coefficient remain unresolved.

The subsequent [rank comparison of scalar mass laws](rank-mass-laplace.md) derives an actual anchored Laplace comparison at large mass with the exactly rescaled independent two-block product. Its deficit is of order \(nk\), excluding an \(O(N)\) lower comparison when transverse modes are omitted. It also proves rank-uniform large-mass energy control and an obstruction to direct first-order stochastic ordering of the normalized actual rank laws; the completed anchored comparison and fixed-mass rank uniqueness remain open.
