# Observation scales in the massive window

## Result

The twenty-fourth-batch [relative binary gate](binary-relative-gate.md) improves the fixed-gate geometry below, but identifies an exact nonlinear first-dressing obstruction. Its narrow full complement theorem has a separate [low-energy child-capture restriction](binary-child-capture.md). The [reduced Hardy form](reduced-hardy-form.md) now proves positivity of the fixed-rank coefficient whose upper bound is derived here. These improvements do not supply the rank criterion in the following observation estimate.

The fixed-rank observation theorem has a useful quantitative refinement at low child energy. For an exact canonical charge equation, testing the bounded child escape observable on each spectator annulus gives an explicit factor of the parent charge $|q|$. If the child smoothing constant has the expected velocity scaling $S_{n,q}(L)\le\gamma_NL/|q|$, the observed continuous component in the far adaptive region is bounded by

$$
C\gamma_N\delta_N
\left(K_N+\frac{K_N^2}{R_0}\right)\|\Psi\|^2,
\qquad \delta_N=\frac1{8\sqrt N},
\tag{1}
$$

where $K_N$ is the coefficient of the complete actual one-power source, including the retained forest correction. Thus $\gamma_NK_N=o(\sqrt N)$ is a concrete useful rank target. A statement that both constants are polynomial in rank does not supply it. The velocity-scaled child estimate across the required zero and threshold windows is not presently proved at general rank.

A separate conditional gap mechanism is also quantitative. If $a_N$ is the optimal reduced physical Hardy coefficient and normalized positive eigenvectors have mean-radius bound $M_N$, then

$$
\varepsilon\ge a_N/M_N^2.
\tag{2}
$$

The accepted binary ground-channel lifts imply the actual upper bound $a_N\le49/8$ for $N\ge3$: the relevant center has nine dimensions, regardless of ambient rank. A radius envelope accommodating a massive-window candidate must already be at least of order $N^{5/6}$. Consequently this Hardy-plus-moment certificate, by itself, does not reach the $N^{-1}$ energy scale.

The exact normalized binary Gaussian calculation identifies an additional implementation cost. Its collective width and radial correction become perturbatively small above the partition scale $\sqrt{nm}\,N^{-1/6}$, but retaining that Gaussian inside a fixed total fast-coordinate ball requires the much larger scale $(nm)^{3/2}N^{-1/2}$. For a balanced split these are $N^{5/6}$ and $N^{5/2}$, respectively. These are statements about the indicated channel model and gate, not positive-eigenvalue bounds.

The actual adaptive cutoff retains its floor $\sqrt{R_0^2+\delta_N^2\rho^2}$. In particular none of the smaller-radius observations below is substituted for that cutoff near $\rho\asymp R_0$. This is a new twenty-third-batch derivation, pending independent review. The binary geometry and actual forest constants were developed with the child-zero-projection subagent. No partner proof of a rank-three point gap is used.

## Low-energy annular escape

Let

$$
D=M+D_{\rm rest},\qquad
\{M,D_{\rm rest}\}=0,\qquad h=M^2,\qquad
D^2=h+D_{\rm rest}^2,
\tag{3}
$$

on the ordinary canonical product domain. The remainder may contain other physical children and free centers. Let $G$ be an even child spectral filter supported in $[0,E_{\rm ch}]$, with its true child point space removed, and let $B_L=\chi_LG$ be a child observation. Assume

$$
\int_{\mathbb R}\|B_Le^{-ith}v\|^2dt\le S_L\|v\|^2.
\tag{4}
$$

The bounded positive escape observable from [Rank-four continuous child observation](rank-four-continuous-child.md#smoothing-and-escape) satisfies

$$
0\le A_L\le S_L,\qquad
i[h,A_L]=B_L^*B_L,\qquad
\|MA_L\|\le \sqrt{E_{\rm ch}}\,S_L.
\tag{5}
$$

It commutes with $D_{\rm rest}$. It need not commute with $M$.

Suppose $(D-q)u=f$. The ordinary product sum of squares gives
$\|D_{\rm rest}u\|\le\|Du\|\le |q|\|u\|+\|f\|$.
Testing the charge-induced Hamiltonian form with $A_Lu$ therefore yields

$$
\begin{aligned}
\|B_Lu\|^2
&\le2|\langle f,(D+q)A_Lu\rangle|,\\
\|(D+q)A_Lu\|
&\le S_L\bigl[(2|q|+\sqrt{E_{\rm ch}})\|u\|+\|f\|\bigr].
\end{aligned}
\tag{6}
$$

Consequently

$$
\boxed{
\|B_Lu\|^2\le
C S_L\|f\|
\bigl[(|q|+\sqrt{E_{\rm ch}})\|u\|+\|f\|\bigr].
}
\tag{7}
$$

This uses only the undifferentiated source. The test belongs to the charge form domain by the energy support in (5), and the identity follows by bounded approximation as in the accepted escape construction. No center weight has been inserted into this test.

Let $\rho=\langle z\rangle$, where $z$ consists of all spectator coordinates, excluding the observed child. Let $\theta_j(z)$ be a smooth quadratic annular partition, with radii $R_j\ge R_{\rm ext}$, bounded overlap and $|d\theta_j|\le C/R_j$. The physical Clifford symbol gives

$$
(D-q)u_j=f_j,\qquad
u_j=\theta_ju,\qquad
f_j=\theta_jf+[D,\theta_j]u.
\tag{8}
$$

The observation commutes with $\theta_j$ because the latter depends only on spectators. The cutoff term in (8) includes the derivatives in every physical spectator factor. Set

$$
U=\|u\|,\qquad F=\|\rho f\|+\|u\|.
\tag{9}
$$

Bounded overlap and the symbol estimate give

$$
\sum_jR_j^2\|f_j\|^2\le C F^2,\qquad
\sum_j\|u_j\|^2\le U^2.
\tag{10}
$$

Apply (7) at child radius $L_j$ and divide by $S_{L_j}/R_j$. Cauchy--Schwarz then proves

$$
\boxed{
\sum_j\frac{R_j}{S_{L_j}}
\|\theta_j\chi_{L_j}Gu\|^2
\le C\left[
(|q|+\sqrt{E_{\rm ch}})FU+R_{\rm ext}^{-1}F^2
\right].
}
\tag{11}
$$

Unlike a fixed-energy bound with all dimensional coefficients absorbed into a constant, (11) retains the low-energy factor. In particular, if $E_{\rm ch}\le b_0q^2$, its first term is $C_{b_0}|q|FU$. The proof also applies to a direct sum of different canonical products, choosing one observed child in each component, provided the smoothing constants are bounded by the displayed common values. It does not identify the different child spaces.

## Actual source coefficient and rank criterion

For an actual eigenstate $H_N\Psi=q^2\Psi$, the accepted [recursive source theorem](recursive-eigenstate-source.md#result) gives the complete forest equation

$$
(T_\alpha+B_\alpha)\eta=q\eta\Gamma_\alpha+s_\alpha,\qquad
\eta=\mathfrak F\Psi,
\tag{12}
$$

with

$$
\|\Omega^{5/2}s_\alpha\|\le \mathcal S_N\|\Psi\|,
\qquad
\|\Omega B_\alpha\|\le\mathcal L_N,\qquad
\|\eta\|\le\|\Psi\|.
\tag{13}
$$

Here $\Omega\ge R_0$ is the full canonical radius. The correction contains the actual inherited connection and compressed diagonals. On each right charge eigenspace put $f=s-B\eta$; then

$$
\|\rho f\|+\|\eta\|
\le K_N\|\Psi\|,\qquad
K_N=1+\mathcal L_N+R_0^{-3/2}\mathcal S_N,
\quad \rho\le\Omega.
\tag{14}
$$

This is the source inserted into (11). No part of $B\eta$ is assigned the stronger weight of $s$.

For $q^2\in[a/(2N),b/(2N)]$, suppose the chosen reduced child observations have a common velocity-scaled sojourn bound

$$
S_{n,q}(L)\le\gamma_N\frac{L}{|q|},
\qquad n<N,\qquad
\operatorname{supp}G_{n,q}\subset[0,b_0q^2].
\tag{15}
$$

Equation (15) is a quantitative target, not a consequence at general rank of the fixed nonthreshold LAP. Child zero energy, true point subtraction and all proper-child thresholds are part of its hypothesis.

If $L_j/R_j\le\tau$ on the annuli under consideration, (11)--(15) imply

$$
\boxed{
\sum_j\|\theta_j\chi_{L_j}G_{n,q}\eta\|^2
\le C_{a,b,b_0}\gamma_N\tau
\left(K_N+\frac{K_N^2}{|q|R_{\rm ext}}\right)\|\Psi\|^2.
}
\tag{16}
$$

This is a conditional estimate on actual analyzed coefficients, since the source in (14) is actual and complete. It estimates the observed reduced continuous component. It does not remove child point components or the spatial observation.

The actual stopping rule is

$$
L(z)=\sqrt{R_0^2+\delta_N^2|z|^2},
\qquad \delta_N=(8\sqrt N)^{-1}.
\tag{17}
$$

In the far spectator region $|z|\ge R_0/\delta_N$, annular observation cutoffs enclosing the stopped support have $L_j/R_j\le C\delta_N$. Moreover
$|q|R_{\rm ext}\ge c_aR_0$
when $R_{\rm ext}\asymp R_0/\delta_N$. Thus (16) proves (1), conditional on (15). Explicit sufficient decay conditions are

$$
\boxed{
\frac{\gamma_NK_N}{\sqrt N}\longrightarrow0,\qquad
\frac{\gamma_NK_N^2}{\sqrt N\,R_0}\longrightarrow0.
}
\tag{18}
$$

For example, if $\gamma_N=O(N^\gamma)$ and $K_N=O(N^\kappa)$, the first condition requires $\gamma+\kappa<1/2$. An unspecified polynomial bound does not meet that requirement. Increasing $R_0$ helps the second term and the intrinsic-source contribution in (14), but does not shrink the critical coefficient $\mathcal L_N$.

Near $|z|\asymp R_0$, the ratio $L(z)/|z|$ is of order one. The factor $\delta_N$ in (1) is unavailable there. The floor therefore leaves a distinct transition region even if (15) and (18) were proved.

## Binary normalization

For a partition $n+m=N$, define

$$
T_{n,m}=
\operatorname{diag}\left(
\sqrt{\frac m{nN}}I_n,-\sqrt{\frac n{mN}}I_m
\right),\qquad
b_i=\operatorname{diag}(x_i,y_i)+c_iT_{n,m}.
\tag{19}
$$

The child tuples are traceless in their respective blocks. Direct calculation gives

$$
\operatorname{Tr}T_{n,m}^2=1,\qquad
|b|^2=|x|^2+|y|^2+|c|^2,\qquad
K_c=-\tfrac12\Delta_{\mathbb R^9}.
\tag{20}
$$

At the block-scalar tuple $x=y=0$, the physical cross-block separation and the normalized center radius are related by

$$
d_{n,m}=\kappa_{n,m}\rho,\qquad
\kappa_{n,m}=\sqrt{\frac N{nm}},\qquad \rho=|c|.
\tag{21}
$$

In particular $\kappa_{n,m}\ge2/\sqrt N$, with equality for a balanced split. If the child radii obey $(|x|^2+|y|^2)^{1/2}\le\delta_N\rho$, their operator-norm perturbation of a center-aligned cross gap is at most $\sqrt2\delta_N\rho$. Relative to the scalar gap this is at most $\sqrt2/16$. This explains the scale of $\delta_N$ in the scalar-block geometry; it does not improve the arbitrary ordered-chart band estimate.

## Collective fast width and fixed gate

The ideal cross-block transverse oscillator has $D_f=16nm$ real bosonic coordinates after the axial gauge direction is removed. Its normalized bosonic vacuum is

$$
\xi_d(z)=(d/\pi)^{D_f/4}e^{-d|z|^2/2},
\qquad d=d_{n,m}.
\tag{22}
$$

Its fermionic ground section is independent of the radial variable $\rho$ at fixed direction. The fast Hamiltonian gap is comparable to $d$, and the exact Gaussian formulas are

$$
\langle|z|^2\rangle_{\xi_d}=\frac{8nm}{d},\qquad
\|\partial_\rho\xi_d\|^2=\frac{2nm}{\rho^2}.
\tag{23}
$$

For the derivative formula, differentiate the logarithm in (22) and use
$\operatorname{Var}(d|z|^2)=D_f/2$.
The radial derivative is orthogonal to the vacuum. Dividing its norm by the fast charge gap gives the correction scale

$$
\frac{\|\partial_\rho\xi_d\|}{\sqrt d}
\asymp
\frac{(nm)^{3/4}}{N^{1/4}\rho^{3/2}}.
\tag{24}
$$

Thus both relative root-mean-square width and this radial correction are governed by

$$
\mathcal R_{n,m}=\sqrt{nm}\,N^{-1/6},\qquad
\frac{\langle|z|^2\rangle}{\rho^2}
=8\left(\frac{\mathcal R_{n,m}}{\rho}\right)^3.
\tag{25}
$$

For a balanced partition and $\rho=C N^{5/6}$, the fast gap is of order $C N^{1/3}$, much larger than $N^{-1}$, while (24) is only of order $C^{-3/2}$. The number of oscillator modes prevents the large gap alone from making the normal column vanish with rank. This calculation concerns a normal column and its correction. It does not assert an uncancelled positive Born--Huang potential; the accepted charge reduction includes the supersymmetric leading cancellation.

There is a sharper statement for a fixed total fast-coordinate gate. Under the vacuum probability, $d|z|^2$ is a gamma random variable of shape $8nm$. Put

$$
\zeta=\frac{dh^2}{8nm}.
\tag{26}
$$

For $0<\zeta<1$, the elementary exponential Markov bound gives

$$
\boxed{
\|\mathbf1_{|z|\le h}\xi_d\|^2
\le\exp\{8nm(\log\zeta+1-\zeta)\}.
}
\tag{27}
$$

Indeed apply Markov's inequality to $e^{-t d|z|^2}$ and choose $t=\zeta^{-1}-1$. A smooth cutoff supported in $|z|\le h$ obeys the same upper bound.

For a balanced split, fixed $h$, and $\rho=C N^{5/6}$, one has $\zeta\asymp N^{-5/3}$. The retained probability tends to zero as $\exp[-cN^2\log N+O_C(N^2)]$. Consequently any normalized vector supported in that gate has overlap at most the square root of (27) with the full ideal vacuum. A uniformly accurate vacuum extraction using this gate requires at least the scale

$$
\rho\gtrsim
\frac{(nm)^{3/2}}{\sqrt N\,h^2}
=\frac{\mathcal R_{n,m}^3}{h^2},
\tag{28}
$$

which is $N^{5/2}$ for a balanced partition and fixed $h$.

The actual forced-child construction uses a fixed physical fast gate and a fixed larger hard tube; see [Forced child fast source](forced-child-fast-source.md#forced-compact-complement-test). Its existing large exterior-radius hypotheses avoid this concentration problem. Equation (28) explains why those fixed gates cannot simply be moved to the natural radius while retaining uniform vacuum capture.

A gate proportional to $\rho$ would instead be governed by (25). That is a possible geometric redesign, requiring new nonlinear slice, potential and commutator estimates. It is not a modification made to the accepted forest here.

## Actual available rank bounds

The ideal calculation above must be distinguished from the proved generic root bounds. [Common fast band](common-fast-band.md#result) gives a lowest-band gap at least $cB/N^{9/2}$ on an arbitrary ordered root collar. An active rank-$k$ child in the adaptive forest has $B_{\rm child}\gtrsim\delta_N\Omega$, hence the available lower bounds are

$$
\Delta_{\rm root}\gtrsim B/N^{9/2},\qquad
\Delta_{\rm child}\gtrsim
\frac{\Omega}{\sqrt N\,k^{9/2}}
\gtrsim\Omega/N^5.
\tag{29}
$$

At $\Omega\asymp N^{5/6}$ these bounds are below $N^{-1}$. This describes the weakness of the available lower bounds, not the true fast gap on every configuration.

The accepted adaptive theorem starts with $R_0\ge C N^{27/2}$. Its ordinary analysis/synthesis comparison uses conservative coefficients

$$
\bar\kappa=C N^{81/4}R_0^{-3/2},\qquad
\bar\alpha=C N^{18}R_0^{-1}.
\tag{30}
$$

At energy $\lambda=N^{-1}$, the relative charge error includes
$\bar\alpha/\sqrt\lambda=C N^{37/2}/R_0$.
Accordingly its stated normalized resolvent comparison tends to zero under

$$
R_0/N^{37/2}\longrightarrow\infty.
\tag{31}
$$

These are the [mass-scale comparison bounds](adaptive-forest-frame.md#mass-scale-comparison-and-remaining-propagation), with stopped Hamiltonians and compatibility retained. The later source improvement has the recurrence

$$
\mathcal S_{j+1}\le
(1+\mathfrak a_NR_0^{-3/2})\mathcal S_j+\mathfrak a_NU',
\qquad R_0^{3/2}\ge2N\mathfrak a_N,
\tag{32}
$$

so the source stays polynomial through at most $N-1$ stages. This controls source growth; it does not add a factor $|q|\sim N^{-1/2}$ to the critical part of (14).

## Free zero Green and spectral density

For the binary center $K=-\Delta_{\mathbb R^9}/2$, dilation gives the exact localized zero-Green scaling

$$
\|\chi_LK^{-1}\chi_L\|
=L^2\|\chi_1K^{-1}\chi_1\|,
\qquad 0<\|\chi_1K^{-1}\chi_1\|<\infty.
\tag{33}
$$

The free charge inverse has the corresponding linear scaling. Thus a plain localized zero-energy Neumann iteration with term $\varepsilon\chi_LK^{-1}\chi_L$ needs $\varepsilon L^2$ small. If its matching scale satisfies $L\gtrsim N^{5/6}$, the massive window instead has

$$
\varepsilon L^2\gtrsim N^{2/3}.
\tag{34}
$$

This is a limitation of that zero-energy perturbative iteration. It is not an upper bound on the actual positive point gap: positive-energy propagation and cancellations can work beyond a zero-energy Neumann regime.

Smoothing depends on spectral density rather than the full zero Green operator. In $d$ free center dimensions, put $k=\sqrt{2\lambda}$. The exact density kernel is

$$
E_K'(\lambda)(x,y)
=(2\pi)^{-d}k^{d-2}
\int_{S^{d-1}}e^{ik\omega\cdot(x-y)}\,d\omega.
\tag{35}
$$

Factorization through the sphere, or the absolute kernel bound on the cutoff support, gives

$$
\|\chi_LE_K'(\lambda)\chi_L\|
\le C_{d,\chi}L^d k^{d-2}.
\tag{36}
$$

For $kL$ below a fixed sufficiently small constant, this has a matching lower bound: test against a normalized nonnegative bump at scale $L$, whose Fourier transform has a nonzero uniformly bounded value on the small sphere. Hence in nine dimensions the low-frequency density scale is $L^9\lambda^{7/2}$. Spectral Plancherel transfers this to the smoothing constant for a filter in the corresponding low-energy window.

This differs from the full zero-Green scale $L^2$. It explains why a quantitative zero-threshold spectral-density theorem could improve an observation argument even when a zero-resolvent estimate is available. No free spectral-density expansion is assigned to an interacting high-rank child.

In particular the formal choice $L=\delta_NN^{5/6}\asymp N^{1/3}$ and $\lambda\asymp N^{-1}$ would lie in the low-frequency regime and give $L^9\lambda^{7/2}\asymp N^{-1/2}$. It is not the observation radius of the present forest near its starting scale: (17) instead gives $L\asymp R_0$. The formal calculation can only motivate a separate rank-dependent cutoff and threshold analysis.

## Actual child interior conditioning

There is an actual alternative to identifying a child with a free position model. The new [full low-window radial bound](low-window-radial-bound.md#spectral-small-ball-comparison) gives, for child rank $n$ and its true physical spectral projection

$$
\Pi_{n,b'}=\mathbf1_{[0,b'/(2n)]}(H_n),
\qquad \mathfrak s_n=\sqrt{n^2-1}\,n^{-1/6},
\tag{37}
$$

the uniform small-ball estimate

$$
\|\mathbf1_{r\le \ell}\Pi_{n,b'}\|^2
\le A_n\left(\frac{\ell}{c\mathfrak s_n}\right)^{\gamma_n},
\quad 0<\ell\le c\mathfrak s_n,
\quad A_n=e^{-a n^2+O_{b'}(n^{1/3}+\log n)},\quad
\gamma_n\asymp n^2.
\tag{38}
$$

If the parent energy is at most $b/(2N)$ and a child filter is supported below $b_0q^2$, then $b_0q^2\le b_0b/(2n)$ for every $n\le N$. Thus (38) applies directly to that actual child filter, including continuous spectral vectors and any true point subtraction:

$$
\|\chi_LG_{n,q}\|^2
\le \|G_{n,q}\|^2
A_n\left(\frac{2L}{c\mathfrak s_n}\right)^{\gamma_n},
\qquad 2L\le c\mathfrak s_n.
\tag{39}
$$

There is no eigenstate premise for the child in (39). It can make a low-energy observation of a large child exponentially small when its radius is below that child's physical barrier.

The condition is empty for the currently chosen common floor $R_0(N)\ge C N^{27/2}$ and $L\ge R_0(N)$, since $\mathfrak s_n\lesssim N^{5/6}$. Even a floor of order $\mathfrak s_N$ is larger than the natural radius of many proper children. A useful insertion therefore needs a genuinely child-rank-dependent geometric scale or a treatment of the intermediate region. Equation (39) does not authorize dropping the actual floor.

## Hardy and a conditional point gap

Let $P_{0,N}$ be the stipulated true zero projection, and define the optimal reduced Hardy coefficient

$$
a_N=
\inf_{\substack{u\in D(q_N),\,u\perp\operatorname{Ran}P_{0,N}\\u\ne0}}
\frac{q_N[u]}{\|\langle r\rangle^{-1}u\|^2}.
\tag{40}
$$

The definition allows $a_N=0$. A positive value is not proved here at every rank. Whenever it is positive, a normalized positive eigenvector obeys

$$
\varepsilon\ge a_N\langle\langle r\rangle^{-2}\rangle_\Psi.
\tag{41}
$$

If $\langle\langle r\rangle\rangle_\Psi\le M_N$, Jensen's inequality for $t\mapsto t^{-2}$ gives (2). More generally,

$$
\boxed{
\|\langle r\rangle^\sigma\Psi\|\le K_{N,\sigma}
\quad\Longrightarrow\quad
\varepsilon\ge a_N K_{N,\sigma}^{-2/\sigma},
\qquad \sigma>0.
}
\tag{42}
$$

Uniformity of the moment constant down to zero positive energy is essential. A constant depending on a prescribed lower bound $\varepsilon_0>0$ does not establish a gap above zero.

The coefficient in (40) has an actual rank-independent upper bound:

$$
\boxed{a_N\le49/8,\qquad N\ge3.}
\tag{43}
$$

To prove it, use the accepted corrected lift of the binary partition $1+(N-1)$, with the stipulated rank-$(N-1)$ zero vector and a smooth compactly supported center profile $f$ away from $c=0$. After the physical dilation and fixed-rank large-separation limit, the lift $\Psi_R$ has

$$
q_N[\Psi_R]
=R^{-2}\left(\tfrac12\|\nabla_cf\|^2+o(1)\right),\qquad
\|\langle r\rangle^{-1}\Psi_R\|^2
=R^{-2}\left(\||c|^{-1}f\|^2+o(1)\right).
\tag{44}
$$

The first line is the accepted charge test-lift estimate after scaling. For the second, the profile's center support stays in a fixed annulus, the normalized fast variables collapse under that scaling, and the internal zero vector is fixed in physical coordinates; dominated convergence and norm convergence of the correction apply. The construction can retain physical support $r\ge c_fR$.

Project away $P_{0,N}$. The accepted [ground moment](ground-measure.md#finite-moment-from-the-exterior-charge-estimate) includes $r\Omega_N\in L^2$. Therefore
$|\langle\Omega_N,\Psi_R\rangle|=o(R^{-1})$
by the exterior support. Subtracting this zero vector changes the weighted norm in (44) by $o(R^{-1})$ and leaves the energy unchanged. Thus (40) is at most the free ratio
$\tfrac12\|\nabla f\|^2/\||c|^{-1}f\|^2$.
The infimum of that ratio in nine dimensions is $(9-2)^2/8=49/8$. For example, radial profiles approximating $r^{-7/2}$ on longer logarithmic annuli approach it. The unequal binary blocks for $N\ge3$ impose no identical-block exchange restriction on this test. This proves (43).

The bound does not use a free kinetic Hardy coefficient in $9(N^2-1)$ dimensions. Supersymmetric transverse cancellation and the internal zero states leave only the nine-dimensional binary center in (44).

For a hypothetical massive-window eigenbranch, the actual radial barrier implies
$\langle r\rangle\ge(c+o(1))\mathfrak s_N$
for every fixed sufficiently small positive $c$. Any uniform mean-radius envelope accommodating that branch must therefore satisfy $M_N\gtrsim N^{5/6}$. Combining this requirement with (43) bounds the numerical certificate in (2) by

$$
\frac{a_N}{M_N^2}=O(N^{-5/3}).
\tag{45}
$$

This upper bound concerns the lower-bound expression supplied by this particular method. It is not an upper bound on an actual eigenvalue or on the smallest positive point eigenvalue. A stronger estimate on the point subspace, or a dynamical exclusion which does not pass through a full ground-complement Hardy inequality and an outer radius envelope, could have a different scale.

## Remaining requirement

The twenty-fifth-batch [threshold residence calculation](mass-window-hardy-weight.md#threshold-residence-obstruction) shows that a filter containing the entire low continuum cannot satisfy the velocity-scaled hypothesis uniformly: even a free packet requires cost $cL^2$, forcing $\gamma_N\ge c|q|L$. Point removal does not repair this at zero continuum energy or at a proper positive threshold. The conditional estimates above therefore require relative-energy selection or an additional recursive escape mechanism.

The new quantitative target (18) concerns a far-region continuous observation, while (39) concerns physical low-energy child conditioning inside a genuinely smaller child radius. Neither currently covers the adaptive floor region, all child point sectors, and every interpartition current at once. The accepted critical source bounds also do not have the small rank exponent required in (18).

Accordingly this calculation supplies no actual numerical lower bound for the general positive point gap and no positive point-spectrum sequence. It separates three missing inputs relevant to the original $N^{-1}$ question: velocity-scaled reduced child propagation with rank control, sharper complete critical-row constants or cancellations, and a rank-dependent geometric treatment through the natural-radius region which retains the actual child core. The fixed-rank endpoint and a qualitative point gap alone do not provide those inputs.
