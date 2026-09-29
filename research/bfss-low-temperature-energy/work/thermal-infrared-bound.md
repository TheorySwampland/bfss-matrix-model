# Thermal infrared bound

This note tests upper-bound methods for the exact full-singlet trace in [the problem](../input/problem.md). It establishes a quantitative obstruction to the full-space static Golden–Thompson bound in the prescribed order of limits, gives a genuine BFSS infrared trace lower bound, and isolates a sufficient relative spectral-counting estimate for mass-uniform thermal energy. It does not prove the latter estimate or a mass-uniform BFSS pressure or energy bound.

The complete note passed an [independent review](thermal-infrared-review.md), which separately checks the actual trace, auxiliary trace, conditional premise, and rank dependence in each statement.

Write \(d=N^2-1\), \(n=9d\), \(\beta=1/t\), and \(H_{N,m}=T+V+F+M\), with \(M=Nm^2r^2/2\). All energies retain the zero specified in the problem. The pointwise estimate \(\|F(X)\|\leq\sqrt{32Nd}\,r\) is from the [operator and pressure calculation](pressure-limit.md#fermion-estimate).

## Static upper-bound obstruction

Consider the full-space Golden–Thompson expression

\[
\mathcal G_{N,m}(\beta)
=\left(\frac{N}{2\pi\beta}\right)^{n/2}
\int_{\mathbb R^n}\operatorname{tr}_{\mathcal F}
e^{-\beta[V(X)+F(X)+M(X)]}\,dX.
\tag{1}
\]

For every positive mass this is finite, and enlarging the singlet trace followed by Golden–Thompson gives \(Z_{N,m}(\beta)\leq Z^{\rm full}_{N,m}(\beta)\leq\mathcal G_{N,m}(\beta)\). The argument below concerns the size of this upper bound, not a lower bound on \(Z_{N,m}\).

**Proposition.** For every \(N\geq2\), \(0<m\leq1\), and \(\beta>0\),

\[
\boxed{
\mathcal G_{N,m}(\beta)
\geq\frac12(2\beta)^{-9d/2}m^{18d}
\exp\left[\frac{32\beta d}{3m^2}-492008\beta N^2\right].
}
\tag{2}
\]

Consequently,

\[
\boxed{
\lim_{m\downarrow0}\liminf_{N\to\infty}
\frac1{N^2}\log\mathcal G_{N,m}(\beta)=+\infty.
}
\tag{3}
\]

Thus retaining the complete quartic potential in this static integral does not make it a mass-uniform planar upper bound. Taking the rank limit first does not repair this particular estimate.

### Commuting center

For a diagonal matrix with ordered eigenvalues \(\lambda_i\), the fermionic energy minimum is

\[
\lambda_{\min}F(X_1)=-8\sum_{i<j}|\lambda_i-\lambda_j|.
\tag{4}
\]

Each positive root has sixteen complex fermion modes with individual energies \(\pm|\lambda_i-\lambda_j|/2\). Set

\[
A=\operatorname{diag}\left(\frac{8(2i-N-1)}N\right)_{i=1}^N,
\qquad X_1^{(0)}=A/m^2,
\qquad X_I^{(0)}=0\quad(I>1).
\]

Then \(\|A\|_{\rm op}\leq8\), \(\operatorname{Tr}A^2=64d/(3N)\), and

\[
V(X^{(0)})=0,\qquad
\lambda_{\min}F(X^{(0)})=-\frac{64d}{3m^2},\qquad
M(X^{(0)})=\frac{32d}{3m^2}.
\tag{5}
\]

The negative static depth is therefore \(-32d/(3m^2)\). It is absent from the nonnegative singlet quantum Hamiltonian because the transverse kinetic energy has not yet been included in (5).

### Volume with uniform rank control

Let \(G_1,\ldots,G_9\) be independent traceless Hermitian Gaussian matrices with joint density

\[
\left(\frac N\pi\right)^{n/2}
\exp\left[-N\sum_I\operatorname{Tr}G_I^2\right].
\]

The event \(\mathcal A=\{\max_I\|G_I\|_{\rm op}\leq8\}\) has probability at least \(1/2\), uniformly for \(N\geq2\). An elementary proof uses a \(1/4\)-net of the complex unit sphere with at most \(9^{2N}\) points. For a fixed unit vector \(v\), \(v^\dagger Gv\) is real Gaussian with variance \((1-1/N)/(2N)\), and

\[
\mathbb P(\|G\|_{\rm op}>8)
\leq2e^{-(16-2\log9)N}.
\]

The union bound over nine matrices is less than \(1/2\) at every \(N\geq2\). Since the Gaussian density is at most \((N/\pi)^{n/2}\),

\[
\operatorname{vol}(\mathcal A)
\geq\frac12\left(\frac\pi N\right)^{n/2}.
\tag{6}
\]

Thicken the center by

\[
X_1=A/m^2+m^2G_1,\qquad X_I=m^2G_I\quad(I>1),
\qquad G\in\mathcal A.
\]

The Jacobian is \(m^{2n}\). On \(\mathcal A\), each \(\|G_I\|_{\rm HS}\leq8\sqrt N\). Therefore

\[
\begin{aligned}
\|[X_1,X_I]\|_{\rm HS}&\leq256\sqrt N,\quad I>1,\\
\|[X_I,X_J]\|_{\rm HS}&\leq128m^4\sqrt N,\quad I,J>1.
\end{aligned}
\]

The eight first-kind pairs and twenty-eight second-kind pairs give

\[
V(X)\leq\frac N2\left[8(256^2N)+28(128^2N)\right]
=491520N^2.
\]

The regulator cross term and remainder are bounded above by \(64N^2m^2\) and \(288N^2m^6\), respectively. The Yukawa perturbation obeys

\[
\|F(X-X^{(0)})\|
\leq\sqrt{32Nd}\,(24\sqrt N m^2)
\leq136N^2m^2.
\]

Thus, for \(m\leq1\),

\[
\lambda_{\min}[V(X)+F(X)+M(X)]
\leq-\frac{32d}{3m^2}+492008N^2.
\tag{7}
\]

Insert this one fermionic eigenvalue in (1) and integrate over the thickened event. Equations (6)–(7) prove (2). In particular, the factor \((\pi/N)^{n/2}\) from volume cancels the potentially harmful \(N^{n/2}\) in the free heat kernel. The proof has no hidden \(N^2\log N\) loss. Taking the limits in the order written gives (3).

This theorem applies to the route that first enlarges the trace to the full Hilbert space. It does not rule out a stronger estimate that retains the exact gauge projection and the transverse quantum dynamics. The large explicit constant is immaterial to the asymptotic obstruction.

## Exact frozen transverse trace

The cancellation missing from (1) is already visible in an exact auxiliary calculation. Freeze \(X_1=X\) and retain the eight transverse kinetic terms, the \(X\)-transverse quartic terms, the Yukawa term linear in \(X\), and the transverse scalar mass. For eigenvalue gaps \(\Delta_{ij}\) and \(\Omega_{ij}=\sqrt{\Delta_{ij}^2+m^2}\), its complete unprojected transverse trace is

\[
Z_{\rm fast}(X;\beta,m)
=2^{8(N-1)}[2\sinh(\beta m/2)]^{-8(N-1)}
\prod_{i<j}
\left[
\frac{\cosh(\beta|\Delta_{ij}|/2)}
{\sinh(\beta\Omega_{ij}/2)}
\right]^{16}.
\tag{8}
\]

The first factor comes from the Cartan fermions and the eight transverse Cartan oscillators. Each positive root contributes sixteen real bosonic oscillators and sixteen complex fermion modes. At zero mass and a nonzero gap, its root factor is \(\coth(\beta|\Delta|/2)^{16}\), which tends to one as the gap tends to infinity. Thus the static negative energy linear in the separation is canceled by the transverse oscillator zero point before any large-distance approximation.

Equation (8) is not a BFSS trace bound. The omitted transverse quartic term is positive, but the omitted Yukawa terms are indefinite. Moreover, a second obstruction appears if one tries to use (8) as a static integral over \(X\). After removing the explicit Cartan factor and setting the mass to zero, the root factor at a simple eigenvalue collision behaves as \(|\Delta|^{-16}\), while the one-matrix Weyl measure contributes only \(|\Delta|^2\). The resulting local factor \(|\Delta|^{-14}\) is not integrable. At positive mass the root factor is finite at collision; a uniform mass-removal estimate still needs further quantum or quartic control of that region. Large-gap cancellation alone does not supply that control.

## Actual singlet infrared lower bound

The scalar-envelope isometry in [smooth multiplicity](smooth-multiplicity.md#scalar-envelope) supplies a useful distinction between a failure of an upper-bound method and a genuine lower bound on the original trace. Its compressed form on conjugation-invariant functions of one matrix is

\[
\frac{P_X^2}{2N}+\frac{Nm^2}{2}\operatorname{Tr}X^2+W_{a,m}(X),
\qquad
W_{a,m}=2(a^2+m^2)\operatorname{Tr}_{\rm ad}R_X+\frac8N\mathcal B(X).
\]

Since \(R_X\leq a^{-1}\) and \(\mathcal B(X)\leq Nd/a^2\),

\[
0\leq W_{a,m}(X)\leq d\left(2a+\frac{2m^2}a+\frac8{a^2}\right).
\]

Take \(a=2\), apply min–max to the isometry, and use the exact invariant one-matrix oscillator trace. This gives the genuine BFSS inequality

\[
\boxed{
Z_{N,m}(\beta)
\geq e^{-\beta d(6+m^2+m/2)}
\prod_{j=2}^N(1-e^{-\beta mj})^{-1}.
}
\tag{9}
\]

In particular, at each fixed \(N\),

\[
\liminf_{m\downarrow0}
\frac{\log Z_{N,m}(\beta)}{\log(1/m)}\geq N-1.
\tag{10}
\]

This proves infrared divergence of the actual full-singlet trace using normalized form-domain states. It does not identify its exact pole. It also does not obstruct a mass-uniform planar pressure bound: the coefficient \((N-1)/N^2\) in normalized pressure vanishes when \(N\) is taken first. A useful upper estimate may therefore include a factor such as \(m^{-cN}\); requiring a pressure bound uniform in both rank and mass would be unnecessarily strong.

The subsequent [zero-threshold count](zero-threshold-count.md) strengthens this result at fixed rank. For every unshifted physical threshold \(u>0\),

\[
\liminf_{m\downarrow0}m^{N-1}
\operatorname{Tr}_{\rm singlet}\mathbf1_{[0,u]}(H_{N,m})
\ge\frac{u^{N-1}}{(N-1)!N!},
\qquad
\liminf_{m\downarrow0}m^{N-1}Z_{N,m}(\beta)
\ge\frac1{N!\beta^{N-1}}.
\]

An exact scalar-envelope compression, interior Weyl-chamber boxes, and their elementary phase-volume count prove these bounds. The same infrared power therefore appears in every positive physical energy window, and the heat coefficient improves on (9). The result remains a lower bound at fixed \(N\); it neither identifies the full leading pole nor controls a relative count or the rank-first limit.

For \(N=2\), the subsequent [complete relative spectral theorem](relative-spectral-bound.md) proves matching bounds on the original singlet trace: \(m^9Z_{2,m}(\beta)\to128\beta^{-9}\), \(m^9\mathscr N_{2,m}(u)\to128u^9/9!\), and \(E_{2,m}(t)\to9t/4\). It uses all nine slow coordinates, the complete Cartan fermion fiber, a global adaptive-coordinate upper bound, and the discrete Weyl projection. Thus that rank has exact finite-threshold relative count and heat limits despite the failure of the scalar-dilation route. The result gives no constants uniform in rank and does not establish (11) below for all energies or the prescribed ordered limit.

The [full Cartan tube construction](fixed-rank-cartesian-infrared.md) extends the lower contribution to every fixed rank: with \(k=9(N-1)\), \(\liminf_{m\downarrow0}m^k\mathscr N_{N,m}(u)\ge256^{N-1}u^k/(N!k!)\) and \(\liminf_{m\downarrow0}m^kZ_{N,m}(\beta)\ge256^{N-1}/(N!\beta^k)\). It improves the earlier one-matrix infrared power by retaining all Cartan positions and fermions in actual normal-tube trial subspaces. A matching upper bound is known here only at rank two; higher-rank cluster strata and rank-uniform estimates remain unresolved.

## Relative counting criterion for energy

A mass-uniform energy bound needs less information than a finite zero-mass pressure. There is a concrete spectral formulation of that distinction.

Let \(E_0(N,m)=\inf\sigma(H_{N,m})\), and define an auxiliary shifted counting function

\[
\mathcal N_{N,m}(u)=
\operatorname{Tr}_{\rm singlet}\mathbf1_{[0,u]}(H_{N,m}-E_0(N,m)),
\qquad u\geq0.
\]

The shift is used only to state a counting property; the physical energy below includes \(E_0\). Suppose a constant \(D<\infty\), independent of \(N,m\), satisfies

\[
\mathcal N_{N,m}(2u)\leq e^{DN^2}\mathcal N_{N,m}(u)
\quad\text{for every }u>0.
\tag{11}
\]

**Proposition.** Under (11),

\[
\boxed{
E_{N,m}(t)\leq g_N(m)+2Dt,
\qquad g_N(m)=E_0(N,m)/N^2.
}
\tag{12}
\]

**Proof.** For \(K=H_{N,m}-E_0\geq0\), set \(Z_K(\beta)=\operatorname{Tr}e^{-\beta K}\). Including the atom at zero, Stieltjes integration gives

\[
Z_K(\beta)=\beta\int_0^\infty e^{-\beta u}\mathcal N_{N,m}(u)\,du.
\]

After changing variables and applying (11),

\[
Z_K(\beta/2)
=\beta\int_0^\infty e^{-\beta u}\mathcal N_{N,m}(2u)\,du
\leq e^{DN^2}Z_K(\beta).
\]

Convexity of \(\log Z_K\) now gives

\[
\frac{\langle K\rangle_\beta}{N^2}
\leq\frac2{\beta N^2}\log\frac{Z_K(\beta/2)}{Z_K(\beta)}
\leq\frac{2D}{\beta}.
\]

Adding the physical ground energy proves (12). ∎

The proved [uniformly vanishing vacuum bound](smooth-frequency-bound.md) would then imply a mass-uniform thermal energy envelope and \(\limsup_{m\downarrow0}\sup_N E_{N,m}(t)\leq2Dt\). This would establish boundedness, not either required full-sequence limit or the sharper low-temperature law. Condition (11) is not proved here. It is a relative counting condition: any multiplicative infrared volume factor in \(\mathcal N\) cancels, even if that factor prevents a finite limiting pressure. Absolute count estimates from the existing oscillator comparison do not imply (11).

The subsequent [relative heat audit](relative-heat-control.md#homogeneous-counterexample) shows that positivity, homogeneous quartic and linear potentials, and even the complete weighted positivity family do not suffice to prove (11). Its explicit finite-component example has a compact zero-energy sector and a flat channel with a positive threshold; the ground-shifted counting ratio diverges as the regulator vanishes at a fixed threshold. This example is not BFSS and does not disprove BFSS spectral doubling, a suitably temperature-dependent heat-ratio bound, or finite mass-removed Gibbs energy.

The same audit supplies a distinct obstruction for the [actual BFSS singlet operator](relative-heat-control.md#bfss-dilation-obstruction): at fixed rank, smooth valley states have energy tending to zero while \(T+V\) diverges, and every fixed nontrivial scalar dilation gives them an energy growing linearly with the valley scale. Thus a dilation comparison with coefficients uniform in small mass cannot prove (11). These are form statements about genuine trial states; they do not determine their Gibbs weights or the required ordered thermal limits.

## Retained quartic comparison

A separate comparison gives a finite-rank improvement whose missing rank dependence can be stated precisely. Put \(H_b=T+V\), acting on scalar functions of all nine matrices, and define

\[
A_N=\left(\frac N{2\pi}\right)^{9d/2}
\int_{\mathbb R^{9d}}e^{-V(X)}\,dX.
\]

The integral is finite for every \(N\geq2\): the dimension-nine case is within the bosonic convergence theorem of [Austing–Wheater](https://arxiv.org/html/hep-th/0101071). A fixed change of coordinate and potential normalization does not change convergence. Golden–Thompson and quartic homogeneity give

\[
\operatorname{Tr}e^{-sH_b}\leq A_Ns^{-27d/4},\qquad s>0.
\tag{13}
\]

The positivity interpolation already proved in [thermal scaling](thermal-scaling.md#logarithmic-bound) retains the quartic term as

\[
H_{N,m}\geq\delta H_b+\frac12M-\frac{32\delta^2d}{m^2},
\qquad0<\delta\leq1.
\]

Dropping the remaining mass and enlarging the trace yields

\[
p_{N,m}(\beta)\leq\frac{\log A_N}{N^2}
+\frac d{N^2}\left[
\frac{32\beta\delta^2}{m^2}+8\log2-\frac{27}{4}\log(\beta\delta)
\right].
\tag{14}
\]

For \(\delta=3\sqrt3\,m/(16\sqrt\beta)\leq1\), this becomes

\[
\boxed{
p_{N,m}(\beta)\leq\frac{\log A_N}{N^2}
+\frac d{N^2}\left[
35\log2+\frac{27}{8}-\frac{81}{8}\log3
-\frac{27}{8}\log\beta+\frac{27}{4}\log\frac1m
\right].
}
\tag{15}
\]

Thus a bound \(\sup_N N^{-2}\log A_N<\infty\) would halve the logarithmic pressure coefficient obtained in [thermal scaling](thermal-scaling.md), and the corresponding half-temperature energy secant coefficient would become \((27/2)t\log(1/m)\). Neither the bosonic convergence theorem alone nor the preceding arguments establish this rank-uniform prefactor. Even if established, it would still leave a logarithmic thermal mass-removal gap. Equation (15) is an unconditional fixed-rank estimate and a conditional planar improvement; it alone does not prove a better rank-uniform bound.

The subsequent [bosonic heat bound](bosonic-heat-bound.md) bypasses this unresolved integral prefactor: quantum linear confinement and a cyclic pair-integral estimate prove \(\operatorname{Tr}e^{-sH_b}\le e^{CN^2}s^{-\frac{27}{4}(N^2+N-2)}\). The extra exponent of order \(N\) vanishes in normalized rank limits. That theorem makes the improved planar logarithmic pressure coefficient unconditional, and a moving convex secant further improves the energy coefficient with an explicit logarithmic correction. It does not prove the bound on \(A_N\) itself or remove the remaining thermal mass divergence.

## Cluster comparison

The [cluster upper route](cluster-trace-upper.md) now proves an exact singlet IMS reduction to \(2^{N-1}\) spectral-block channels with total localization energy error \(O(R^{-2})\). Both the error and the logarithm of the channel count have vanishing normalized pressure cost when rank is taken first. On a channel with interblock gaps at least \(r>0\), the complete connecting Yukawa term obeys the arbitrary-state form bound

\[
H_{\rm fast}+F_Z+F_{A,c}
\ge(1-\varepsilon)H_{\rm fast}
-\frac{320d}{3\varepsilon r^2}
-\frac{4N}{\varepsilon r}\|A_\perp\|_{\rm HS}^2,
\qquad0<\varepsilon<1.
\]

Here \(H_{\rm fast}\) retains the exact cross-oscillator and cross-fermion zero-point cancellation, \(F_Z\) contains transverse cross-coordinate Yukawa terms, and \(F_{A,c}\) is the transverse block-diagonal Yukawa acting on cross fermions. The estimate holds for all states. If \(r\ge16/(\varepsilon m^2)\), half of the block-diagonal transverse regulator absorbs its last term. The [independent audit](cluster-yukawa-review.md) checks the oscillator completion, fermionic pairing estimate, full local Hamiltonian comparison, and frozen full-trace consequence.

The subsequent [local cluster theorem](cluster-local-trace.md) now proves a full-singlet Dirichlet trace bound when the internal traceless matrices in all nine directions have operator norm below a fixed \(M\). Relative centers and cross excitations remain unrestricted. For \(K\) blocks and \(r\ge16/(\varepsilon m^2)\),

\[
\operatorname{Tr}_{\rm singlet}e^{-\beta H^D_{\Omega_{M,r}}}
\le e^{C_{\beta,M,r,\varepsilon}N^2}
\left[2\sinh\!\left(\frac{\beta m}{2\sqrt2}\right)\right]^{-9(K-1)}.
\]

The constant is uniform in rank and partition and stays bounded in mass when \(r=16/(\varepsilon m^2)\). The infrared factor is subplanar because \(K\le N\). The [trace review](cluster-compact-trace-review.md) checks the infinite-dimensional fast fiber and the block-volume normalization. An [internal-amplitude IMS estimate](cluster-amplitude-review.md#internal-amplitude-localization) controls the cost of reaching the bounded-amplitude branch. On that branch, signed oscillator curvature also recovers the complete internal quartic with error \(O(N^2M^4/r^3)\), under the stated gap condition.

These local regions do not themselves cover the complete space. The later [global valley reduction](cluster-global-control.md) supplies a different complete cover, with a mass-independent heat bound on the region where the quartic dominates the possible negative fermionic energy. At sufficiently low temperature and small fixed positive mass it proves \(\log(Z/Z_v)=O(N^{-1})\), normalized thermal-energy difference \(O(N^{-1})\), and actual Gibbs probability outside its valley \(O(N^{-1})\). The remaining trace problem is therefore the explicit valley, including its high internal amplitudes and dense spectra. The [directional-cover obstruction](cluster-direction-cover.md) proves that fixed-gap recursion with fixed-amplitude terminal blocks cannot cover it, even if all matrix-index directions are allowed.

The [charged local trace](cluster-charge-control.md) also improves the treatment of residual gauge coupling. A block-pair reference oscillator gives \(Q_{\rm ref}\ge\phi_N(C_{\rm int})\) and a highest-weight degree penalty. Its replacement error is absorbed by the longitudinal regulator under the existing separation condition. The resulting product of internal block heat traces retains all charged representations with an explicit energy penalty. No rank-uniform replacement by internal singlet traces has been proved.

## Verification and remaining estimate

An independent collaborator rederived the fermion minimum, Gaussian-net probability, quartic coefficient, regulator and Yukawa errors, volume cancellation, and the ordered-limit conclusion in (2)–(3), and checked (8)–(12). The scalar-envelope compression used in (9) is owned by the separate multiplicity calculation; (9) follows from its pointwise upper potential bound and the invariant oscillator spectrum. The review clarified that the collision singularity is a zero-mass statement about the unprojected auxiliary trace. A second independent collaborator derived (13)–(15) and distinguished the fixed-rank convergence theorem from the missing normalized prefactor bound.

The upper-bound investigation identifies a definite failed route and a sharper target. Static potential integration creates an extensive artificial negative well. Quantum transverse cancellation and arbitrary-state cluster estimates give a complete Dirichlet trace bound on bounded-internal-amplitude regions; the global localization additionally reduces the actual low-temperature thermal problem to its explicit valley. A mass-uniform thermal upper estimate still needs control of that valley with its dense spectra, large internal amplitudes, and charged block sectors, or a relative counting estimate such as (11). The exact fixed-rank-two calculation supplies a separate mass-removed thermal limit, but no rank-uniform estimate. The homogeneous counterexample and BFSS dilation obstruction exclude particular general arguments, not the remaining BFSS conclusions. Fixed-mass rank uniqueness and finite ordered thermal mass removal remain unproved.
