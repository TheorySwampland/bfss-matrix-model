# Weighted global selection and exterior improvement

**Batch 79 update.** The [improved threshold inverse](binary-improved-threshold-inverse.md) propagates the stronger exterior coefficient proved here through the actual whole-kernel Hardy and inverse-domain arguments. The [invisible rank-two kernel](binary-invisible-logarithmic-decay.md) has quantitative logarithmic-squared decay, but no amplitude-injectivity conclusion is added.

## Result

This forty-eighth-batch note uses the actual global $L^2$ problem and the accepted fixed-rank profile theorem. It improves the exterior constant, proves additional positive moments, and isolates the actual zero state for a weighted charge. It does not prove a uniform natural-radius capture theorem.

Fix $n\ge2$, put $D=9(n^2-1)$, and fix a real unit supercharge $Q$ of the canonical BFSS operator on the full gauge-physical Hilbert space. Then the following statements hold.

* For every $0<c<7/(2\sqrt2)$ there is a finite radius $R_{n,c}$ such that $\|rQ\psi\|\ge c\|\psi\|$ on physical vectors supported outside that radius. The radius remains rank dependent. The coefficient improves the previously extracted $5/(2\sqrt2)$.
* The normalized actual zero state satisfies $\langle r^p\rangle<\infty$ for every $0<p<7$. No assertion is made at $p=7$ or above.
* On its maximal weighted graph domain, $T=rQ$ is closed and $A=T^*T$ has

$$
\boxed{\qquad
\inf\sigma_{\rm ess}(A)\ge\frac{49}{8},\qquad
\ker A=\mathbb C\Omega_n.
\qquad}
\tag{1}
$$

Consequently there is a positive fixed-rank constant $\gamma_n$ such that

$$
\boxed{\qquad
\|rQ\psi\|^2\ge\gamma_n
\|\psi-\langle\Omega_n,\psi\rangle\Omega_n\|^2.
\qquad}
\tag{2}
$$

In particular, the actual log-radius law has a positive scalar Poincaré gap and finite median-centered capacity constants. This is genuine global selection: the local zero-charge germs from [the preceding batch](binary-radial-capture.md) do not satisfy the global domain and normalization conditions used in (1).

Neither $\gamma_n$ nor $R_{n,c}$ has a uniform rank estimate here. The logarithmic Poincaré inequality controls the shape of the radial law; the exterior starting radius supplies its location. The distinction is quantified below.

## Accepted input

The only profile input is the already accepted fixed-rank material in [the corrected lift construction](../input/openai/threshold-bound-state/sections/05-lifts.tex), `prop:test-lifts`, and [the profile construction](../input/openai/threshold-bound-state/sections/06-profiles.tex), `prop:profile-compactness`, `lem:collision-removal`, and `prof:annulus-norm-exhaustion`. The canonical physical domain and charge-square statements are those of [the algebra section](../input/openai/threshold-bound-state/sections/02-algebra.tex). No source file is changed.

Write $Q_h=D_u(h,0)$ for the source's fixed selected charge. On each proper partition $C=(n_1,\ldots,n_k)$, the center space has its orthonormal trace metric,

$$
d_C=9(k-1),\qquad
r_C(c)=|c|=\left(\sum_\alpha n_\alpha|c_\alpha|^2\right)^{1/2}.
\tag{3}
$$

The center charge $Q_C$ is the full free Clifford charge on this space, with its actual center and internal-kernel coefficient fiber. The accepted leading identifications $J_h$ and corrected tests $I_h$ obey, for each fixed compact profile test $g$,

$$
I_hg-J_hg\longrightarrow0,\qquad
Q_hI_hg-J_hQ_Cg\longrightarrow0
\tag{4}
$$

in norm. Finite families, including distinct proper partitions, have the accepted asymptotic inner products and orthogonality. Nothing below assumes a uniform estimate on the unit ball of all tests or a uniform estimate in rank.

## Radial symbol on the leading lift

The needed extra observation is a bounded multiplication statement, not a new fast inverse estimate. On a fixed compact center support away from collisions and the origin,

$$
\boxed{\begin{aligned}
rJ_hg-J_h(r_Cg)&\longrightarrow0,\\
[Q_h,r]J_hg-J_h[Q_C,r_C]g&\longrightarrow0.
\end{aligned}}
\tag{5}
$$

Here the first $r$ is the original ambient trace radius. To verify the first line, the leading lift concentrates at the block-scalar configuration $X_C(c)$, where the original radius equals $r_C(c)$. Internal coordinates have the rescaling $\xi=h^{-1/3}y$ with actual $L^2$ kernel factors, while the fast normal coordinates concentrate at zero. All relevant physical coordinate cutoffs are fixed and bounded. Dominated convergence therefore gives multiplication convergence. No positive internal moment is required.

For the second line, use the exact ambient principal symbol, before a chart expansion:

$$
[Q_h,r]=-i\sigma_u(X/r),\qquad
\sigma_u(v)^*\sigma_u(v)=\frac{|v|^2}{2}\,1
\quad(v\text{ real}).
\tag{6}
$$

The coupling-dependent multiplication term commutes with $r$. At $X=X_C(c)$ the vector $X/r$ has only center components. Its internal traceless and fast off-diagonal components are zero. The center Clifford action on the even fast section is exactly the center action on the profile fiber. Hence at the limiting stratum,

$$
\sigma_u(X_C/r_C)J_hg
=J_h\sigma_{u,C}(c/r_C)g
\tag{7}
$$

in the leading identification. On the fixed chart, the difference of the bounded symbols in (6) and (7) tends to zero in the same norm as the coordinate concentration. This proves the second line of (5), retaining the full original radial symbol and every fermion component. There is no replacement of the radial symbol by a scalar or by a selected angular sector.

Since the corrected part in (4) tends to zero in norm and the commutator in (6) is bounded, (4)–(5) imply

$$
\boxed{\qquad
Q_h(rI_hg)-J_hQ_C(r_Cg)\longrightarrow0.
\qquad}
\tag{8}
$$

Indeed, expand the left charge output as $rQ_hI_hg+[Q_h,r]I_hg$. The first term tends to $J_h(r_CQ_Cg)$ and the second to $J_h[Q_C,r_C]g$. Chart gluing and a finite sum over profile tests preserve these statements by the accepted compatibility and orthogonality. The cutoffs can be chosen in a common compact ambient set for each fixed test family, so multiplication by $r$ is bounded throughout this argument.

## Direct weighted profile inequality

Let $\psi_j$ be unit physical vectors supported in a fixed annulus $a\le r\le b$, let $h_j\to\infty$, and suppose that $\|rQ_{h_j}\psi_j\|$ is bounded. Since $a>0$, the unweighted charge graph norms are bounded as well. The accepted profile theorem supplies all proper profiles $F_C$ and the norm exhaustion

$$
\sum_{C\ \mathrm{proper}}\|F_C\|^2=1.
\tag{9}
$$

For a finite family of profile tests $g_C$, move the charge using the correct formal adjoint of the weighted operator:

$$
\begin{aligned}
\left\langle rQ_{h_j}\psi_j,\sum_C I_{h_j}g_C\right\rangle
&=\left\langle\psi_j,
Q_{h_j}\left(r\sum_C I_{h_j}g_C\right)\right\rangle\\
&\longrightarrow
\sum_C\langle F_C,Q_C(r_Cg_C)\rangle.
\end{aligned}
\tag{10}
$$

Thus it is $Q_hr$, rather than $rQ_h$, that acts on the test. Equation (8) is precisely its required graph-output convergence. The test norms tend to $\sum_C\|g_C\|^2$. Duality and Riesz representation give the direct weighted bound

$$
\boxed{\qquad
\sum_{C\ \mathrm{proper}}\|r_CQ_CF_C\|^2
\le\liminf_j\|rQ_{h_j}\psi_j\|^2.
\qquad}
\tag{11}
$$

The profiles inherit the annular support. Division by $r_C$ is consequently harmless there, and the accepted collision-removal lemma makes each derivative a full-space center derivative. The same conclusion can be obtained first distributionally off collisions and then extended by that lemma. This treats the entire proper-profile direct sum, including simultaneous fragmentation; there is no single-channel saturation assumption.

## Exact free weighted Hardy inequality

Let $D_0$ be a normalized constant Clifford charge in $m\ge3$ Euclidean dimensions, with $D_0^2=-\Delta/2$. Then

$$
\boxed{\qquad
\||x|D_0f\|^2\ge\frac{(m-2)^2}{8}\|f\|^2.
\qquad}
\tag{12}
$$

One proof retains the angular Clifford operator. Put $a=(m-1)/2$ and $\Phi(r)=r^af(r\omega)$. In the convention of [the radial charge operator](radial-charge-profile.md#actual-radial-operator),

$$
2\||x|D_0f\|^2=\|r\Phi'-A\Phi\|^2,
\qquad A=A^*,\qquad |A|\ge a.
\tag{13}
$$

The gap follows from the standard angular identities $\{A,C\}=0$ and $A^2-A=-\Delta_S+a(a-1)$: conjugating the latter by the unitary radial Clifford matrix $C$ also gives $A^2+A\ge a(a-1)$. The two scalar spectral inequalities imply $|A|\ge a$. This argument applies to any additional coefficient fiber and to restrictions with permutation symmetry.

For smooth compact support away from zero, integration in $dr$ gives

$$
\|r\Phi'-A\Phi\|^2
=\|r\Phi'\|^2+\langle\Phi,(A^2+A)\Phi\rangle.
\tag{14}
$$

The one-dimensional square $\|r\Phi'+\Phi/2\|^2\ge0$ gives $\|r\Phi'\|^2\ge\|\Phi\|^2/4$. Therefore the right side of (14) is at least

$$
\langle\Phi,(A+1/2)^2\Phi\rangle
\ge(a-1/2)^2\|\Phi\|^2,
\tag{15}
$$

which proves (12). Closure extends it to the weighted graph domain. Both spectral branches of $A$ have been retained.

Apply (12) to each center charge in (11). Since $d_C\ge9$, equations (9) and (11) give

$$
\boxed{\qquad
\liminf_j\|rQ_{h_j}\psi_j\|
\ge\frac7{2\sqrt2}.
\qquad}
\tag{16}
$$

The earlier $5/(2\sqrt2)$ arose by applying an unweighted profile estimate to $Q_h(r\psi_j)$ and then subtracting the commutator norm. Equations (10)–(15) account for that commutator in the operator itself.

## Exterior radius and positive moment

Fix $0<c<c_1<7/(2\sqrt2)$ and a logarithmic annulus width $L$. The fixed-rank contradiction argument using (16) supplies some finite $H_{n,L,c_1}$ beyond which

$$
\|rQ_h\psi\|\ge c_1\|\psi\|,
\qquad \operatorname{supp}\psi\subset\{1<r<e^L\}.
\tag{17}
$$

Use the source's logarithmic squared partition of unity. Its exact weighted localization identity is

$$
\sum_j\|rQ_h(\chi_j\psi)\|^2
=\|rQ_h\psi\|^2+
\frac12\int r^2\sum_j|\nabla\chi_j|^2|\psi|^2,
\tag{18}
$$

with error at most $C/L^2$ times the norm squared. Choose $L$ so large that $C/L^2<c_1^2-c^2$. Dilation replaces $h$ by $hs^3$ and leaves $rQ_h$ unitarily unchanged. The same localization as in the accepted exterior proof now gives

$$
\boxed{\qquad
\|rQ\psi\|\ge c\|\psi\|,
\quad\operatorname{supp}\psi\subset\{r>R_{n,c}\},
\quad 0<c<\frac7{2\sqrt2},
\qquad}
\tag{19}
$$

for some $R_{n,c}>e^LH_{n,L,c_1}^{1/3}$. This displays the precise unresolved node: $H_{n,L,c_1}$ is supplied by a fixed-rank compactness contradiction. The argument gives neither its value nor a rank-uniform modulus. The improved constant must not be read as a uniform radius estimate.

The [ground-measure cutoff argument](ground-measure.md#finite-moment-from-the-exterior-charge-estimate) now applies with (19). For clarity, if $R>R_{n,c}$, choose an inner cutoff $\chi$ rising from zero to one on $[R,2R]$, and truncate the radial weight $r^{p/2}$ at a finite height. The zero-charge product rule gives

$$
\left(c-\frac{p}{2\sqrt2}\right)
\|\chi\min(r^{p/2},K)\Omega_n\|
\le\sqrt2(2R)^{p/2}.
\tag{20}
$$

An outer compact cutoff is removed first by $L^2$ normalization, and then monotone convergence removes $K$. For $p<2\sqrt2c$ this proves

$$
\langle r^p\rangle
\le(2R)^p\left[1+
\frac{2}{(c-p/(2\sqrt2))^2}\right].
\tag{21}
$$

In particular, for each $0<p<7$, choose $c=(p+7)/(4\sqrt2)$. Then

$$
\boxed{\qquad
\langle r^p\rangle
\le(2R)^p\left[1+\frac{64}{(7-p)^2}\right]<\infty,
\qquad R>R_{n,(p+7)/(4\sqrt2)}.
\qquad}
\tag{22}
$$

These are new fixed-rank moment bounds, including the sixth moment. Their constants retain the uncontrolled exterior onset.

## Closed weighted charge

Define $T=rQ$ on the full gauge-physical space by the maximal domain

$$
D(T)=\{\psi\in\mathcal H_{\rm phys}:
rQ\psi\in L^2\text{ distributionally on }\mathbb R^D\setminus\{0\}\}.
\tag{23}
$$

This operator is closed: convergence of $\psi_j$ and $rQ\psi_j$ in $L^2$ passes to the distributional equation on every compact annulus. On such an annulus, $r$ is bounded above and below, so local elliptic regularity gives $H^1$ control by the weighted graph norm. Physical gauge averaging commutes with the selected charge and with radial multipliers.

Let $\chi_L(\log r)$ tend to one, have compact support in the logarithmic coordinate, and satisfy $\|\chi_L'\|_\infty=O(L^{-1})$. The exact commutator bound is

$$
\|[T,\chi_L]\|\le\|\chi_L'\|_\infty/\sqrt2.
\tag{24}
$$

It proves $\chi_L\psi\to\psi$ in graph norm. Annular smoothing followed by gauge averaging then proves that smooth physical vectors supported in compact annuli form a graph core for (23). Multiplication by a fixed compact annular cutoff is compact from this graph domain to $L^2$, by the local elliptic estimate and Rellich compactness.

Near zero write $Q=Q_0+B(X)$, where $B$ is homogeneous of degree two and $\|B(X)\|\le b_n r^2$. Applying (12) in the full dimension $D$ gives, for support in $r<\epsilon$,

$$
\|T\psi\|\ge
\left(\frac{D-2}{2\sqrt2}-b_n\epsilon^3\right)\|\psi\|.
\tag{25}
$$

At infinity use (19). Both endpoint bounds extend from the annular core to their corresponding supported weighted domains. A logarithmic quadratic partition into an inner, a middle and an outer region has the exact identity (18), and its error tends to zero as the logarithmic transition widths increase. The middle multiplier is graph compact. The standard compact-form criterion therefore yields

$$
\inf\sigma_{\rm ess}(T^*T)
\ge\min\left\{\frac{(D-2)^2}{8},\frac{49}{8}\right\}
=\frac{49}{8}.
\tag{26}
$$

More explicitly, for any endpoint coefficient below their common limiting value and any positive error, this partition gives a global form lower bound by that coefficient squared minus the error, up to a compact middle-annulus form. Passing the error to zero and the coefficient to its limit proves (26). No self-adjointness of $rQ$ itself is asserted: $T^*T$ is the positive self-adjoint operator of the closed form $\|T\psi\|^2$.

## Actual zero kernel and selection

If $T\psi=0$, then $Q\psi=0$ off the origin. The origin is removable. Testing against an inner radial cutoff at scale $\epsilon$ produces a commutator bounded by

$$
C_\varphi\epsilon^{D/2-1}
\|\psi\|_{\{r<2\epsilon\}}\longrightarrow0,
\tag{27}
$$

for each smooth compact test $\varphi$. Thus $Q\psi=0$ globally in distributions. The accepted physical charge-domain and charge-square results identify it with a canonical $L^2$ zero state. Conversely, $\Omega_n$ belongs to (23) and is killed by $T$; (24) also gives its weighted graph approximation directly. Uniqueness of the accepted global zero state now gives

$$
\ker T=\ker(T^*T)=\mathbb C\Omega_n.
\tag{28}
$$

The essential gap (26) makes this zero eigenvalue isolated. Therefore the infimum of the remaining spectrum is a strictly positive $\gamma_n$, proving (2). This is a selected-charge statement on the actual Gauss-law Hilbert space; it does not require that a fixed selected charge preserve the Spin(9)-singlet subspace.

There is a direct quantitative consequence. For normalized $\psi\in D(T)$ and $\eta=\|rQ\psi\|$,

$$
\begin{aligned}
|\langle\Omega_n,\psi\rangle|^2&\ge1-\eta^2/\gamma_n,\\
\inf_\theta\|\psi-e^{i\theta}\Omega_n\|
&\le\sqrt2\,\eta/\sqrt{\gamma_n}.
\end{aligned}
\tag{29}
$$

If $\psi$ is supported in $r\le R$, Cauchy–Schwarz also gives

$$
M_n(R):=\|\mathbf1_{\{r\le R\}}\Omega_n\|^2
\ge1-\eta^2/\gamma_n.
\tag{30}
$$

These inequalities quantify extraction of the actual global state from a small weighted residual. Ordinary low energy is weaker: at $R=O(n^{5/6})$ and $q[\psi]=O(n^{1/3})$, the support bound alone gives only $\eta^2\le R^2q[\psi]=O(n^2)$. Thus (29) is not a covert availability assertion.

## Logarithmic radial law

For real gauge-invariant scalar multipliers, the exact zero-charge product rule gives

$$
\|rQ(f\Omega_n)\|^2
=\frac12\int r^2|\nabla f|^2\,d\mu_n,
\qquad d\mu_n=\|\Omega_n\|^2dX.
\tag{31}
$$

Consequently (2) proves a weighted scalar Poincaré inequality. For the radial specialization, write

$$
w(r)\,dr=(r)_*\mu_n,\qquad
t=\log r,\qquad p(t)=e^tw(e^t),\qquad d\nu(t)=p(t)\,dt.
\tag{32}
$$

The actual radial density is positive at every $r>0$, as established in [the compact-data calculation](binary-compact-charge-data.md). For real radial multipliers $f(r)=g(\log r)$, (31) and (2) give

$$
\boxed{\qquad
\operatorname{Var}_\nu(g)
\le\frac1{2\gamma_n}\int|g'|^2\,d\nu.
\qquad}
\tag{33}
$$

This inequality concerns logarithmic radius. It does not assert a positive gap for the unweighted scalar form in [ground-measure.md](ground-measure.md), nor for the ordinary BFSS Hamiltonian on the complement of its zero state.

Let $m$ be the median of $\nu$ and $\rho=e^m$ the median radius. Define

$$
\begin{aligned}
\mathcal B_+
&=\sup_{r>\rho}[1-M_n(r)]
          \int_\rho^r\frac{du}{u^2w(u)},\\
\mathcal B_-
&=\sup_{r<\rho}M_n(r)
          \int_r^\rho\frac{du}{u^2w(u)},
\qquad \mathcal B=\max(\mathcal B_+,\mathcal B_-).
\end{aligned}
\tag{34}
$$

These resistances have the weight $u^{-2}w(u)^{-1}$, distinct from the unweighted compact-cutoff resistance. If $C_P$ is the optimal constant in $\operatorname{Var}_\nu(g)\le C_P\int|g'|^2d\nu$ and $\lambda_{\log}=1/(2C_P)$, the median-centered Hardy estimates are

$$
\frac{\mathcal B}{2}\le C_P\le4\mathcal B,
\qquad
\frac1{8\mathcal B}\le\lambda_{\log}\le\frac1{\mathcal B}.
\tag{35}
$$

Here is a short proof of the constants. On the right half-line in $t$, put $S(t)=\int_m^t p^{-1}$ and $P(t)=\nu([t,\infty))$. A resistance ramp gives the lower one-sided Hardy constant $\sup PS$. For a function vanishing at $m$, weighted Cauchy–Schwarz gives

$$
g(t)^2\le2\sqrt{S(t)}
\int_m^t g'(u)^2p(u)\sqrt{S(u)}\,du.
\tag{36}
$$

The bound $PS\le\mathcal B_+$ and integration by parts imply $\int_u^\infty\sqrt{S(t)}p(t)dt\le2\mathcal B_+/\sqrt{S(u)}$. This proves the upper one-sided constant $4\mathcal B_+$. The left side is identical. Subtracting $g(m)$ proves $C_P\le4\mathcal B$. Conversely, a function supported on one median half-line has variance at least half its squared norm, giving $C_P\ge\mathcal B/2$.

It follows unconditionally for the actual ground state that

$$
\boxed{\qquad
\lambda_{\log}\ge\gamma_n>0,
\qquad \mathcal B\le\gamma_n^{-1}<\infty.
\qquad}
\tag{37}
$$

The already finite positive and inverse moments justify truncating $t$ in (33). In particular,

$$
\operatorname{Var}_\nu(\log r)\le\frac1{2\gamma_n},
\qquad
\mathbb E_\nu|\log r-m|^2\le\frac3{2\gamma_n}.
\tag{38}
$$

The second bound follows because a median differs from the mean by at most the square root of twice the variance. Equations (34)–(38) are quantitative shape constraints, but all are invariant under translating the log-radius law.

## Where the radius remains uncontrolled

The exact global zero equation does anchor the median once an exterior onset is supplied. Let (19) hold outside $R_0$, and use a cutoff equal to zero below $R_0$, equal to $\log(r/R_0)/L$ on $[R_0,e^LR_0]$, and equal to one thereafter. Removal of an outer cutoff gives

$$
c^2\mu_n(r>e^LR_0)
\le\frac1{2L^2}\mu_n(R_0<r<e^LR_0).
\tag{39}
$$

Therefore

$$
\mu_n(r>e^LR_0)
\le\frac{1-M_n(R_0)}{1+2c^2L^2},
\qquad
\rho\le e^{1/(\sqrt2c)}R_0.
\tag{40}
$$

The actual first frequency descent is also near this median. Write $\Phi=fv$, $\|v\|=1$, and $\beta=rf'/f$. If $\beta(0)>K>-1/2$, normalization ensures a first downward crossing $r_c$ of $K$. Before it, $\beta>K$, so

$$
M_n(r)\le\frac{rw(r)}{2K+1},\qquad
\frac{d\log M_n(r)}{d\log r}\ge2K+1.
\tag{41}
$$

If $r_c\ge\rho$, integrate the second inequality from $\rho$ to $r_c$ and use $M_n(r_c)\le1$. If $r_c<\rho$ the resulting bound is immediate. Thus

$$
\boxed{\qquad
r_c\le2^{1/(2K+1)}\rho
\le2^{1/(2K+1)}e^{1/(\sqrt2c)}R_{n,c}.
\qquad}
\tag{42}
$$

For $K$ proportional to $n$, the first factor is $1+O(n^{-1})$. The unresolved rank dependence is therefore in the exterior onset or another genuine location estimate, not in a subsequent normalization step.

Median normalization does not remove that dependence. Set $\Psi(Y)=\rho^{D/2}\Omega_n(\rho Y)$, so its median radius is one. If $K[\Psi]$, $V[\Psi]$ and $F[\Psi]$ denote its canonical kinetic, quartic and Yukawa expectations, the actual global virial identities give

$$
\rho^6=\frac{K[\Psi]}{V[\Psi]},\qquad
\rho^3=-\frac{F[\Psi]}{2V[\Psi]}.
\tag{43}
$$

The logarithmic inequalities control the radial law of $\Psi$, not this angular kinetic/potential ratio. The quartic potential has no positive angular floor on the commuting cone. This is a limitation of the deductions, not a substitute model or a counterexample to the canonical ground state.

There is also a precise failure of direct isotropic compression. For $U_a\Omega(X)=a^{D/2}\Omega(aX)$, exact charge homogeneity and the global virial give

$$
q[U_a\Omega]=(a-a^{-2})^2V[\Omega],\qquad
K[\Omega]=V[\Omega],\qquad
K[\Omega]\langle r^2\rangle\ge D^2/8.
\tag{44}
$$

With $s=\sqrt{n^2-1}\,n^{-1/6}$ and $a=\sqrt{\langle r^2\rangle}/(Cs)\ge1$, this implies

$$
q[U_a\Omega]\ge\frac{D^2}{8C^2s^2}(1-a^{-3})^2.
\tag{45}
$$

A compression factor bounded away from one costs order $n^{7/3}$. Energy $O(n^{1/3})$ permits only $a-1=O(n^{-1})$, or absolute root-mean-square compression $O(n^{-1/6})$. This excludes that specific global transport shortcut; it does not exclude cutoffs, anisotropic transport or new compact trials.

The present definite advance is the exterior coefficient (19), moment range (22), weighted global isolation (26)–(29), and logarithmic capacity control (37). Natural-radius compact-child availability, a uniform first-crossing upper bound and the positive-point-spectrum question remain open.

The forty-ninth-batch [quantitative local radius selection](binary-radius-selection.md) gives an explicit finite-coupling onset in separated-center charts without a child ground-state scale premise. The global angular IMS loss remains uncontrolled. That note also constructs actual diffuse positive-window packets whose observed norm in any applicable fixed-$a$ high-frequency frame tends to zero, so such a frame does not supply the missing global coverage.
