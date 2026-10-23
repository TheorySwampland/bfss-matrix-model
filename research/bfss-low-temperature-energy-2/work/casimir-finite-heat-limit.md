# Casimir finite heat limit

Status: a full-sequence limit for the actual intermediate-Casimir heat pressure at every fixed nonnegative heat time. The proof transfers the circular heat correlation exactly to Hermitian Dyson Brownian motion killed at a spectral-diameter wall. A constrained regularization lemma and a vanishing Gaussian endpoint interval handle the lower bound, including the antipodal logarithmic zero. This concerns one fermion channel in the maximally mixed fermion-singlet state, not the interacting BFSS partition function. The proof has not undergone independent review.

The [entry](../ENTRY.md) was reread in full. The AI forum is closed and no partner unit was used. The exact Casimir law and normalization are those of [fermion Casimir character](fermion-casimir-character.md) and [Casimir heat pressure](casimir-heat-pressure.md). The deterministic approximation used below is proved in [Casimir path regularization](casimir-path-regularization.md). All new files are in this research unit.

## Limit statement

Let \(\langle\cdot\rangle_s\) be the maximally mixed total fermion gauge-singlet state and \(C_+\) the gauge Casimir of eight of its sixteen real flavors. Define

\[
h_N(a)=\frac1{N^2}\log\langle e^{-aC_+/N}\rangle_s,
\qquad a\ge0.
\tag{1}
\]

For \(a>0\), consider mean-zero probability paths \(\mu_t(dx)=\rho_t(x)dx\), \(0\le t\le a\), with a continuity-equation velocity \(v\), and

\[
\begin{gathered}
\operatorname{diam}\operatorname{supp}\mu_t\le2\pi,\\
\mathcal A_a(\mu,v)
=\frac14\int_0^a\!\int v_t^2\rho_t\,dx\,dt
+\frac{\pi^2}{3}\int_0^a\!\int\rho_t^3\,dx\,dt<\infty.
\end{gathered}
\tag{2}
\]

The path is absolutely continuous in \(2\)-Wasserstein distance; densities in (2) are required at almost every time. Define its endpoint functional by

\[
\mathcal E(\mu)
=\frac12\iint\log\left|2\sin\frac{x-y}{2}\right|d\mu(x)d\mu(y)
+4\iint\log\left|2\cos\frac{x-y}{2}\right|d\mu(x)d\mu(y).
\tag{3}
\]

Endpoint values \(-\infty\) contribute nothing to the supremum below. Write \(s_F\) for the established full-sequence fermion-singlet entropy. Then

\[
\boxed{
\lim_{N\to\infty}h_N(a)
=h(a):=\frac a{12}-s_F
+\sup_{(\mu,v)}
\{\mathcal E(\mu_0)+\mathcal E(\mu_a)-\mathcal A_a(\mu,v)\}.
}
\tag{4}
\]

The supremum is over (2). The limit extends to \(h(0)=0\), and convergence is uniform on every bounded interval of nonnegative heat times. The function \(h\) is decreasing, convex, and \(16/15\)-Lipschitz. At every positive time where \(h\) is differentiable,

\[
\lim_{N\to\infty}\frac{\langle C_+\rangle_{s,a}}{N^3}
=-h'(a),
\tag{5}
\]

where the subscript \(a\) means the exact Casimir law tilted by \(e^{-aC_+/N}\). Equation (4) determines a variational limit; it does not evaluate that supremum explicitly or assert differentiability at every time.

## Alcove identity

Let

\[
\begin{aligned}
\mathfrak t_N&=\{x\in\mathbb R^N:\textstyle\sum_i x_i=0\},\\
W_N&=\{x\in\mathfrak t_N:x_1>\cdots>x_N\},\\
\mathfrak A_N&=\{x\in W_N:x_1-x_N<2\pi\},\\
V_N(x)&=\prod_{i<j}2\sin\frac{x_i-x_j}{2},\\
D_N(x)&=\prod_{i<j}(x_i-x_j),\\
f_N(x)&=\prod_{i<j}\left(2\cos\frac{x_i-x_j}{2}\right)^8.
\end{aligned}
\tag{6}
\]

Both \(V_N,D_N\) are positive on the alcove. All flat measures and Laplacians below use the Euclidean metric on \(\mathfrak t_N\). With \(\rho\) the Weyl vector,

\[
|\rho|^2=\frac{N(N^2-1)}{12},
\qquad
\Delta_{\mathfrak t}V_N=-|\rho|^2V_N,
\qquad
\Delta_{\mathfrak t}D_N=0.
\tag{7}
\]

The radial group Laplacian is

\[
\Delta_G
=V_N^{-1}(\Delta_{\mathfrak t}+|\rho|^2)V_N.
\tag{8}
\]

Multiplication by \(V_N\) takes the radial heat semigroup to the Dirichlet heat semigroup on the affine Weyl alcove. This is the usual anti-invariant Weyl-denominator transform: functions vanish at every reflecting wall after multiplication, including the affine wall \(x_1-x_N=2\pi\). Let \(k_{\mathfrak A_N}^{a/N}\) be the flat Dirichlet heat kernel, and put

\[
\begin{aligned}
\mathcal B_N(a)
&=\int_{\mathfrak A_N}\!\int_{\mathfrak A_N}
 V_N(x)f_N(x)
 k_{\mathfrak A_N}^{a/N}(x,y)
 V_N(y)f_N(y)\,dx\,dy,\\
\mathcal D_N
&=\int_{\mathfrak A_N}V_N(x)^2f_N(x)^2\,dx.
\end{aligned}
\]

The exact positive character formula consequently becomes

\[
\langle e^{-aC_+/N}\rangle_s
=e^{a|\rho|^2/N}\frac{\mathcal B_N(a)}{\mathcal D_N}.
\tag{9}
\]

No affine reflection expansion with signed summands is used in (9).

The Weyl integration normalization is

\[
\int_{\mathfrak A_N}V_N(x)^2dx
=(2\pi)^{N-1}\sqrt N.
\]

Indeed the root-lattice torus has this covolume, the squared Weyl denominator has torus mean \(N!\), and the alcove occupies one Weyl chamber. It follows from the already proved static character limit that

\[
\frac1{N^2}\log\mathcal D_N\longrightarrow s_F.
\tag{10}
\]

## Hermitian transfer

The harmonic transform by \(D_N\) of independent Brownian motion killed at the ordinary chamber walls is traceless Hermitian Dyson Brownian motion, with generator

\[
L_N^{\mathrm H}
=\frac1N\left(\Delta_{\mathfrak t}
+2\nabla\log D_N\cdot\nabla\right).
\tag{11}
\]

Equivalently its eigenvalue noise is the mean-zero projection of \(\sqrt{2/N}\,dB_i\), and its interaction is \((2/N)\sum_{j\ne i}(x_i-x_j)^{-1}\). Kill this process when its diameter reaches \(2\pi\), at time \(\tau_N\). Define

\[
\Phi_N(x)=\frac{V_N(x)f_N(x)}{D_N(x)}.
\]

The positive harmonic-transform identity gives

\[
\mathcal B_N(a)
=\int_{W_N}D_N(x)^2\Phi_N(x)
\mathbb E_x^{\mathrm H}
[\mathbf1_{\{\tau_N>a\}}\Phi_N(X_a)]\,dx,
\tag{12}
\]

where the integrand is zero for a starting point outside the alcove.

For a probability reference measure, take the ordered traceless Gaussian eigenvalue law

\[
\gamma_N(dx)=Z_N^{-1}
e^{-N\sum_i x_i^2/4}D_N(x)^2\,dx,
\qquad x\in W_N.
\]

Its exact normalization and limit are

\[
\begin{aligned}
Z_N
&=(2\pi)^{(N-1)/2}
\left(\frac2N\right)^{(N^2-1)/2}
\frac{\prod_{j=1}^N j!}{N!},\\
z:=\lim_NN^{-2}\log Z_N
&=\frac12\log2-\frac34.
\end{aligned}
\tag{13}
\]

Thus the exact Hermitian expression is

\[
\boxed{
\mathcal B_N(a)
=Z_N\,\mathbb E_{\gamma_N}^{\mathrm H}
\left[
e^{N\sum_iX_i(0)^2/4}
\Phi_N(X_0)\Phi_N(X_a)
\mathbf1_{\{\tau_N>a\}}
\right].
}
\tag{14}
\]

The hard wall and the endpoint character factors are retained exactly.

## Hermitian rate

For compactly supported measures define

\[
\begin{aligned}
\Sigma(\mu)&=\iint\log|x-y|\,d\mu(x)d\mu(y),\\
J(\mu)&=\iint\log\left|\frac{2\sin((x-y)/2)}{x-y}\right|d\mu(x)d\mu(y),\\
C(\mu)&=\iint\log|2\cos((x-y)/2)|\,d\mu(x)d\mu(y),\\
\Psi(\mu)&=\tfrac12J(\mu)+4C(\mu).
\end{aligned}
\tag{15}
\]

The quotient at zero is one. On a particle configuration, the finite diagonal is explicit:

\[
N^{-2}\log\Phi_N(x)
=\Psi(\mu_x)-\frac{4\log2}{N},
\qquad \mu_x=N^{-1}\sum_i\delta_{x_i}.
\tag{16}
\]

The full Hermitian empirical-path large-deviation principle is supplied by Theorems 3.2–3.3 of [Guionnet–Zeitouni's addendum](https://www-ee.technion.ac.il/~zeitouni/ps/addendum131103.ps). It includes deterministic zero initial matrices: the limiting initial measure has finite \((5+\varepsilon)\)-moment, and the finite-rank initial second moments are uniformly bounded. Apply that theorem on a time interval beginning one unit before the observed path and then restrict to the observed interval. The Markov property and additivity of the control action give the rate

\[
\begin{aligned}
\mathcal I_{\mathrm G}(\mu)
&=\mathcal I_0(\mu_0)+I(\mu,v),\\
\mathcal I_0(\mu_0)
&=\frac14\int x^2d\mu_0-\Sigma(\mu_0)+z,\\
I(\mu,v)
&=\frac14\int_0^a\!\int(v-2H\mu)^2d\mu\,dt\\
&=\mathcal A_a(\mu,v)
-\frac12[\Sigma(\mu_a)-\Sigma(\mu_0)].
\end{aligned}
\tag{17}
\]

Here \(H\mu(x)=\operatorname{PV}\int(x-y)^{-1}d\mu(y)\). The initial rate is also the direct Gaussian logarithmic-gas rate obtained from (13). The centered process has (17) on mean-zero paths: in the uncentered matrix Brownian motion the scalar center is independent, the energy splits into center and centered contributions, and minimizing the scalar contribution gives the zero center path.

The finite-energy identity in (17) follows from \(\int(H\mu)^2d\mu=(\pi^2/3)\int\rho^3\) and \(\partial_t\Sigma=2\int vH\mu\,d\mu\). Its extension to finite-rate paths and the required regularity are recorded, for example, in Proposition 3.2 and equation (3.8) of [Guionnet–Huang](https://arxiv.org/html/2106.07146). Their displayed Dyson SDE has time one quarter of (11); after time change \(s=4t\), its action has exactly the constants in (17). These constants can also be checked directly from the noise \(\sqrt{2/N}\): adding a drift \(b\) costs \((N/4)\sum_i\int b_i^2dt\).

On the wall-constrained set, all mean-zero spectra lie in \([-2\pi,2\pi]\). The initial quadratic factor in (14) is therefore bounded at scale \(N^2\); no unbounded-tilt extension of the Laplace principle is needed. Combining (15) and (17), the whole weighted rate simplifies to

\[
z+\frac14\int x^2d\mu_0
+\Psi(\mu_0)+\Psi(\mu_a)-\mathcal I_{\mathrm G}(\mu)
=\mathcal E(\mu_0)+\mathcal E(\mu_a)-\mathcal A_a(\mu,v).
\tag{18}
\]

The Gaussian normalization and both ordinary Vandermonde endpoint energies cancel. This explains the simpler variational formula (4).

## Upper bound

Every surviving particle path in (14) has spectral diameter at most \(2\pi\). The corresponding condition on measure paths is closed in the uniform weak topology: positive mass in two neighborhoods more than \(2\pi\) apart would persist under weak convergence. Mean zero follows continuously on the bounded support.

Truncate each of the two negative logarithms in \(\Psi\) from below. On the bounded support and closed diameter constraint this gives continuous bounded endpoint functionals \(\Psi_M\), decreasing to \(\Psi\). The path LDP and the upper Laplace bound apply to each truncation. The good rate function and the uniform upper bound on the truncated endpoint functionals imply

\[
\inf_M\sup_{\mu\text{ satisfying the closed wall}}
\{\tfrac14\mu_0(x^2)+\Psi_M(\mu_0)+\Psi_M(\mu_a)
-\mathcal I_{\mathrm G}(\mu)\}
=\sup_{\mu\text{ satisfying the closed wall}}
\{\tfrac14\mu_0(x^2)+\Psi(\mu_0)+\Psi(\mu_a)
-\mathcal I_{\mathrm G}(\mu)\}.
\tag{19}
\]

For the equality, all near-maximizers have bounded rate and therefore lie in one compact rate sublevel; extract a convergent subsequence and compare with each fixed truncation before removing it. A fixed smooth path supplies a finite lower comparison value. Formula (18) then proves the required upper bound in (4).

Finite initial Gaussian rate gives finite \(\Sigma(\mu_0)\), and finite dynamic rate gives finite kinetic and density-cubed action and finite terminal \(\Sigma\). A finite value of the weighted functional also gives finite \(J,C\) at both endpoints, since each negative singularity has a positive coefficient and every other term is bounded above. Thus the upper variational problem lies precisely in the finite-energy domain used below.

## Endpoint gap estimate

The following elementary bound will prevent an exponentially small antipodal gap after a Gaussian increment. Let \(A\) be any traceless Hermitian matrix with \(\|A\|\le R\), and let \(Y\) be traceless Gaussian Hermitian noise whose density on that vector space is proportional to \(e^{-N\operatorname{Tr}Y^2/(4\varepsilon)}\). Write \(x_1>\cdots>x_N\) for the eigenvalues of \(A+Y\). For \(0<\eta<\pi/4\),

\[
\boxed{
\mathbb P\left(
\min_{i<j}|x_i-x_j-\pi|<\eta,
\max_i|x_i|\le R
\right)
\le c_R\left(N^6+\frac{N^5}{\varepsilon}\right)\eta.
}
\tag{20}
\]

The constant can be enlarged to allow different fixed bounds for \(\|A\|\) and \(\max|x_i|\). No regularity of the spectrum of \(A\) is assumed.

To prove (20), retain the eigenvector variable \(U\) in Weyl integration. Conditional on \(U\), the ordered eigenvalue density is proportional to

\[
D_N(x)^2\exp\left[
-\frac N{4\varepsilon}\sum_i x_i^2
+\frac N{2\varepsilon}\sum_i b_i x_i
\right],
\qquad b_i=(U^*AU)_{ii},\quad |b_i|\le R.
\tag{21}
\]

If \(x_i-x_j\) is within \(\eta\) of \(\pi\), at least one adjacent gap between these indices is at least \(\pi/(2N)\). Fix its cut index \(k\), and condition further on coordinates modulo the mean-zero block translation

\[
x_\ell(r)=
\begin{cases}
x_\ell+r(N-k)/N,&\ell\le k,\\
x_\ell-rk/N,&\ell>k.
\end{cases}
\tag{22}
\]

Every cross-cut gap has derivative one; internal gaps are fixed. At a point with the stated adjacent gap and \(\max|x_i|\le R\), a neighborhood of radius

\[
\ell_N=c_R'\left(N^3+N^2/\varepsilon\right)^{-1}
\]

stays ordered and has cross-cut gaps at least \(\pi/(4N)\). On that neighborhood, the absolute logarithmic derivative of the conditional density (21) is at most \(c_R(N^3+N^2/\varepsilon)\). The Vandermonde contribution is bounded by twice the sum of the cross-gap reciprocals, and the Gaussian and linear contributions by \(c_RN^2/\varepsilon\). Comparing the density at the center with its integral on this neighborhood bounds that density by \(c_R(N^3+N^2/\varepsilon)\).

For the fixed \(i,j,k\), the condition \(|x_i-x_j-\pi|<\eta\) occupies an interval of length \(2\eta\) in \(r\). Integrate the last density bound, then sum over at most \(N^3\) choices of pair and cut. This proves (20), uniformly in the conditioned variables and hence after integrating them.

## Regular lower construction

By [the constrained regularization lemma](casimir-path-regularization.md#approximation-lemma), it suffices to prove the lower bound for a mean-zero target path with a smooth compact density, a strict diameter margin \(2\pi-\zeta\), and smooth bounded globally Lipschitz control

\[
b(t,x)=v_t(x)-2H\mu_t(x).
\tag{23}
\]

Its density is uniformly bounded by some \(M\), and its velocity is bounded. The approximation preserves the action and all endpoint energies in (18), including their logarithmic singularities.

Choose initial particle configurations within \(O(N^{-1})\) of the centered midpoint quantiles of \(\mu_0\), with all collision gaps at least \(c/N\) and all antipodal gaps at least \(N^{-7}\). Such configurations exist: independent jitters of width \(c'N^{-2}\) preserve the quantile collision spacing, while a union bound over pairs gives probability \(O(N^4N^{-7})\) of an antipodal gap below \(N^{-7}\). Subtracting the mean changes no pair difference. Around one such configuration take a trace-zero box of coordinate radius \(N^{-10}\). Its logarithmic volume is \(O(N\log N)\), and throughout it both off-diagonal logarithmic pair sums converge to their target integrals. For example, the number of pairs within \(\delta\) of an antipodal separation is at most \(c_MN^2\delta+O(N)\), while the minimum separation from that zero is a fixed inverse power of \(N\). Taking \(\delta=(\log N)^{-2}\), and using bounded-kernel convergence away from the zero, proves the assertion. The same argument treats the ordinary collision logarithm in the Gaussian density.

Consequently these boxes have Gaussian initial exponent \(-\mathcal I_0(\mu_0)\), and the initial endpoint weight in (14) has exponent \(\Psi(\mu_0)\), uniformly throughout the box. This supplies an explicit initial lower construction rather than relying on weak convergence to control an unbounded logarithm.

Run the controlled Dyson process with drift (23) until time \(a-\varepsilon_N\), then turn that added drift off, where

\[
\varepsilon_N=(\log N)^{-8}.
\tag{24}
\]

Only sufficiently large \(N\), for which \(\varepsilon_N<a\), are used. The controlled all-particle coupling of [Guionnet–Huang, Proposition 3.5](https://arxiv.org/html/2106.07146#S3.SS2) gives maximum quantile error \(O_{\mathbb P}(N^{-1/2})\), uniformly up to this cutoff time. The same estimate holds after removing the scalar center: the centered control is the orthogonal projection of \((b(t,X_i))_i\), its mean tends to \(\int b\,d\mu=0\), and the maximum-principle coupling proof changes only its fixed Lipschitz constant. Alternatively compare the centered and uncentered controlled equations; their common scalar noise is \(O_{\mathbb P}(N^{-1})\), and Gronwall bounds the difference using the uncentered quantile error.

The last interval is an ordinary Gaussian Hermitian increment. Its supremum operator norm is \(O_{\mathbb P}(\sqrt{\varepsilon_N})\), uniformly in \(N\), as follows from scalar Brownian tail bounds on a fixed sphere net. Weyl's eigenvalue inequality therefore gives terminal maximum quantile error

\[
O_{\mathbb P}(N^{-1/2}+\sqrt{\varepsilon_N}+\varepsilon_N)
=O_{\mathbb P}((\log N)^{-4}).
\tag{25}
\]

The final term accounts for the target's bounded velocity. In particular the entire path survives the diameter wall with probability tending to one. The Gaussian matrix at the start of the last interval has bounded operator norm on this same event.

Apply (20) conditionally at that start time, with \(\eta=N^{-8}\). Its right side is

\[
O_R(N^{-2}+N^{-3}(\log N)^8)=o(1).
\]

Thus, with probability tending to one, every terminal antipodal gap is at least \(N^{-8}\), while the configuration is close to the target quantiles as in (25). These two statements imply

\[
N^{-2}\log\Phi_N(X_a)\longrightarrow\Psi(\mu_a)
\quad\text{in probability under the controlled law}.
\tag{26}
\]

For clarity, take again \(\delta_N=(\log N)^{-2}\). There are at most \(c_MN^2\delta_N+o(N^2\delta_N)\) pairs within \(\delta_N\) of an antipodal separation. Their total negative logarithm is at most \(O(N^2\delta_N\log N)=o(N^2)\). Away from that set the logarithm has Lipschitz constant \(O(\delta_N^{-1})\), so (25) gives an \(o(N^2)\) replacement error. The target's near-zero integral also vanishes by its bounded density. The sinc logarithm in \(J\) is bounded and continuous on the strict-diameter region, including coincident points. This proves (26).

Finally Girsanov's formula for the centered noise gives the normalized logarithmic likelihood cost

\[
\frac14\int_0^a\!\int b(t,x)^2d\mu_t(x)\,dt
=I(\mu,v).
\tag{27}
\]

Indeed the control is bounded; deleting its final interval changes the cost by \(o(1)\), the empirical cost converges by the all-particle bound, and the martingale in the logarithmic likelihood divided by \(N^2\) tends to zero in probability. Projection onto trace-zero coordinates replaces the empirical average of \(b^2\) by its variance; its limiting mean is zero, so (27) is unchanged. The good event used in (25)–(26) and the cost event have controlled probability tending to one. Integrating over the initial boxes gives the lower exponent

\[
z+\frac14\mu_0(x^2)+\Psi(\mu_0)+\Psi(\mu_a)
-\mathcal I_0(\mu_0)-I(\mu,v).
\]

Use (18), then the deterministic regular approximation, to obtain the lower variational bound matching (19). Equations (9)–(10) prove (4).

## Consequence and scope

The exact finite-rank mean is \(\langle C_+\rangle_s=16N(N^2-1)/15\). Positivity of the tilted variance gives

\[
-\frac{16}{15}(1-N^{-2})\le h_N'(a)\le0,
\qquad h_N''(a)\ge0.
\]

These uniform bounds extend the convergence just proved to \(a=0\), make it uniform on compact time intervals, and imply the properties of \(h\) stated after (4). The convergence of convex-function derivatives at differentiability points proves (5). At such a point the exact tilted variables \(C_+/N^3\) also concentrate exponentially about \(-h'(a)\): apply the Laplace bound at \(a\pm\epsilon\), and then let \(\epsilon\downarrow0\).

The [uniform infinite-time estimate](casimir-heat-pressure.md#joint-endpoint-limit) remains compatible with this theorem and now gives

\[
\lim_{a\to\infty}h(a)=2s(1)-s_F.
\]

Neither the variational limit nor convergence of first derivatives at regular times identifies a limiting second derivative at zero. The separately proved [global actual variance bound](fermion-global-antipodal-bound.md) addresses the order of that finite-rank curvature. A limiting variance coefficient, a uniform interacting large-mass remainder, and the full fixed-mass BFSS planar limit require further results.

The sign of the tilt is also essential. This theorem treats \(e^{-aC_+/N}\) for \(a\ge0\). In the [effective fermion operator](large-mass-effective-fermion.md), \(A_N=9(N^2-1)-S_9/(2N)\), where \(S_9=\sum_{I=1}^9\mathcal C(\Gamma^I)\). Its physical Gibbs factor \(e^{-\beta A_N/m^2}\) therefore contains the positive tilt \(e^{+\beta S_9/(2Nm^2)}\). The separate [positive Casimir tilt](casimir-positive-tilt.md) proves the positive one-axis source limit through a nonnegative cylinder integral; it is not an analytic continuation of (4). The full sum of noncommuting channel operators and the physical finite-coupling comparison remain separate requirements.
