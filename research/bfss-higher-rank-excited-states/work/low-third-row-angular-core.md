# Low-third-row angular core

Date: 2026-10-12. Status: new parameter-dependent angular-fiber and supported-form deduction, pending independent review. The unit [ENTRY.md](../ENTRY.md) was read in full for this continuation. This note keeps the first, second, and third angular scales separate in the adaptive Gram argument. It identifies an actual core for arbitrary positive third orbital row, gives the exact overlap condition for the combined adaptive and Casimir cores, and records a completed large-first-row exclusion regime.


Subsequent result in the same batch: [the root-weighted core](su3-root-weighted-core.md) reaches $\delta n^{2/3}$ uniformly through all row ratios and ties. The [fixed-cutoff gluing theorem](fixed-third-row-threshold-gluing.md) consequently removes the overlap restriction of the intermediate estimates below.

## Parameter-dependent orbital estimate

For an integral dominant orbital weight $\nu$, write

$$
n=\nu_1,\qquad b=\nu_2,\qquad m=\nu_3>0,\qquad r=\nu_4,
\qquad d_\nu=\sqrt{m(m+5)+r(r+3)}.
$$

Choose any reference energy $\mathcal E>0$ with $\mathcal E\ge F(b,m,r)$. For $n\ge12544$, put

$$
\Delta(n,d_\nu,\mathcal E)
=3368\sqrt n\max\left\{\frac{\mathcal E}{d_\nu},n^{1/6}\right\}.
\tag{1}
$$

Then the actual bosonic form satisfies, on every configuration shape,

$$
\boxed{
T+V_4\ge F(b,m,r)+\frac{n^2}{22|X|^2}
-\Delta(n,d_\nu,\mathcal E).
}
\tag{2}
$$

There is no lower bound on $m/n$. Bounded positive $m$ and a zero fourth row are included. The constants in (1) are absolute.

### Fiber proof

Use the existing [adaptive Gram identity](adaptive-gram-angular-core.md#exact-regularization-identity). For $Q=|X|^2$, $S=Q-q_1$, and the inflation $q'_1=q_1+7t$, $q'_i=q_i+t$ for $2\le i\le8$, its exact lower comparison is

$$
\frac12A(q)+V_4(X)
\ge F+\frac{n^2}{11(Q+14t)}
-\frac{2451n}{t}-6tS-21t^2.
\tag{3}
$$

For a unit vector in the finite-dimensional orbital multiplicity fiber, denote its expectation on the left by $e$. The same exact SO(7) penalty and scalar potential comparison give

$$
e\ge\frac{d_\nu^2}{4q_3},\qquad
B(q)\ge\frac34q_2q_3,\qquad B(q)\le V_4(X)\le e.
$$

Therefore $e<2\mathcal E$ implies

$$
q_3\ge\frac{d_\nu^2}{8\mathcal E},\qquad
S\le7q_2\le\frac{448\mathcal E^2}{3d_\nu^2}.
\tag{4}
$$

Set $Q_0=n^2/(4\mathcal E)$. If $Q\le Q_0$, the universal angular Casimir gives

$$
e\ge\frac{n^2}{2Q}\ge F+\frac{n^2}{22Q},
$$

since $(1/2-1/22)n^2/Q\ge20\mathcal E/11\ge F$. If $Q>Q_0$ and $e\ge2\mathcal E$, the same conclusion follows from $F+n^2/(22Q)<(13/11)\mathcal E$.

Only $Q>Q_0$ and $e<2\mathcal E$ remains. Put

$$
H=\max\{\mathcal E/d_\nu,n^{1/6}\},\qquad t=\sqrt n/H.
$$

Since $d_\nu^2\le2n^2+8n\le4n^2$ for $n\ge4$, the condition $n\ge112^2$ gives $56d_\nu\le n^{3/2}$. Thus

$$
14t\le14\sqrt n\,d_\nu/\mathcal E\le n^2/(4\mathcal E)=Q_0<Q,
$$

and $Q+14t\le2Q$. The three losses in (3) are bounded respectively by

$$
2451\sqrt nH,\qquad
896\sqrt nH,\qquad
21\sqrt nH.
$$

The last uses $H^3\ge\sqrt n$. Their sum is (1), proving (2) on every fiber vector. The energy split introduces no spectral projection or discarded norm. Positive-form integration through the full-measure regular Gram set and closure give the actual form, exactly as in the adaptive core note.

## Classical scale and bounded shift

For $b\ge m\ge r\ge0$ with $m>0$, let $s=m+r$ and $K=3\,2^{-2/3}$. Grouping the two smaller radii in the definition of $F$ gives

$$
\boxed{
K(bs)^{2/3}\le F(b,m,r)
\le K(bs)^{2/3}\left(1+\frac{mr}{3b^2}\right).
}
\tag{5}
$$

Indeed, for $u=q_2+q_3$ one has $m^2/q_2+r^2/q_3\ge s^2/u$. Dropping $q_2q_3$ leaves the two-radius minimization with charges $(b,s)$. For the upper bound use its minimizer

$$
q_1^0=2^{-1/3}b^{4/3}s^{-2/3},\qquad
u^0=2^{-1/3}s^{4/3}b^{-2/3},\qquad
q_2:q_3=m:r,
$$

and retain the resulting $q_2q_3$ term. In particular $F\asymp(bm)^{2/3}$ with absolute constants for $0\le r\le m$.

The same minimization supplies a uniform bounded-shift scale

$$
\Omega_+(b,m,r)
=\frac{(1+b)^{2/3}}{(1+m+r)^{1/3}}.
\tag{6}
$$

For every fixed $D$ and every pair of dominant nonnegative triples $p,p'$ with $\|p-p'\|_\infty\le D$,

$$
\boxed{|F(p')-F(p)|\le C_D\Omega_+(p).}
\tag{7}
$$

Here is a direct derivation that remains valid at a vanishing row. At a positive minimizer the stationarity identities give, with $B=b^{4/3}s^{-2/3}$,

$$
2^{-1/3}B\le q_1\le B,\qquad
\frac{m}{2\sqrt B}\le q_2\le\frac{2^{-1/3}m}{\sqrt B},
$$

and the corresponding bounds for $q_3$ with $r$. They follow from $b^2=2q_1^2(q_2+q_3)$ and

$$
s=\sqrt2\,[q_2\sqrt{q_1+q_3}+q_3\sqrt{q_1+q_2}],
$$

using $q_1\ge q_2\ge q_3$. The envelope derivatives therefore obey

$$
\partial_bF\le2^{1/3}b^{-1/3}s^{2/3},\qquad
\partial_mF,\partial_rF\le2b^{2/3}s^{-1/3}.
\tag{8}
$$

The $r$ derivative at zero is the right derivative. Monotonicity brackets a fixed shift by simultaneous positive shifts of all three charges. Integrating (8) along that path proves (7); even when $m=r=0$, its singularity is only $t^{-1/3}$ and is integrable. Reversing the comparison handles downward shifts. Thus (7) does not import a compact-cone constant as $m/b\to0$.

## Actual supported core with fermions

Let a total ordinary highest weight be $(n,b,m,r)$, and let $D$ bound its fixed fermionic orbital shifts. Set

$$
n_-=n-D,\qquad n_+=n+D,
\qquad d_- =\sqrt{(m-D)(m-D+5)},
$$

and assume $n_-\ge12544$, $m>D$. Choose a common reference $\mathcal E\ge F(b,m,r)+L$, where $L=C_D\Omega_+(b,m,r)$ is a valid shift bound in (7). Define

$$
\Delta_* =3368\max\left\{
\frac{\sqrt{n_+}\mathcal E}{d_-},n_+^{2/3}\right\}.
\tag{9}
$$

All orbital constituents then satisfy (2) with error at most $\Delta_*$. Summing them and adding the actual Yukawa bound gives

$$
\boxed{
H_3\ge F(b,m,r)+\frac{n_-^2}{22|X|^2}
-(\Delta_*+L)-B_3|X|.
}
\tag{10}
$$

Consequently every vector supported in $|X|\le R$ satisfies

$$
\boxed{q_3[u]\ge\left[F(b,m,r)+\frac{n_-^2}{44R^2}\right]\|u\|^2}
\tag{11}
$$

whenever

$$
R^2\le\frac{n_-^2}{88(\Delta_*+L)},\qquad
R^3\le\frac{n_-^2}{88B_3}.
\tag{12}
$$

This is an actual supported-form inequality, uniform over all shape degenerations and row ties. Exact superspin uses the same inequality on its finite ordinary constituent sum after enlarging $D$; radial localization need not preserve superspin itself.

### Exact threshold insertion

Suppose $\tau$ is an actual sector threshold with the proved upper bound $\tau\le F(b,m,r)+U$, where $U=C_\tau\Omega_+(b,m,r)$. Set

$$
K_*:=\Delta_*+L+U.
\tag{12a}
$$

Replacing $F$ by $\tau-U$ in (10) gives the exact-threshold version

$$
\boxed{
q_3[u]\ge\left[\tau+\frac{n_-^2}{44R^2}\right]\|u\|^2,
\quad
R^2\le\frac{n_-^2}{88K_*},\quad
R^3\le\frac{n_-^2}{88B_3},\quad
\operatorname{supp}u\subset\{|X|\le R\}.
}
\tag{12b}
$$

Only the threshold upper bound enters this insertion. In particular, the sharp all-color internal lower remainder is an exterior input, not a condition of (12b).

The constants are uniform in every row ratio. To make this explicit, assume $m\ge\max\{2D,1\}$ and $n\ge\max\{2D,25088\}$, and choose $\mathcal E=F+L$. Equations (5)–(7) and $d_-\ge m/2$ give

$$
\frac{\mathcal E}{d_-}\le A_D\Omega_+,
\qquad A_D=8\,3^{1/3}+2C_D.
$$

Since $n_+\le3n/2$ and $n_-\ge n/2$,

$$
K_*\le C_*\max\{\sqrt n\Omega_+,n^{2/3}\},
\qquad
C_*=6736\max\{A_D,1\}+C_D+C_\tau.
$$

Thus any fixed

$$
0<\varepsilon\le\min\left\{1,(352C_*)^{-1/2},(352B_3)^{-1/3}\right\}
$$

makes (12b) valid whenever

$$
R\le\varepsilon\min\{n^{2/3},n^{3/4}\Omega_+^{-1/2}\}.
\tag{12c}
$$

The resulting excess is at least $n^2/(176R^2)$. These constants depend only on the fixed finite modules, their shift bound, and the universal upper-remainder and Yukawa constants; they do not depend on $b/m$ or $r/m$. For support in $|X|\le2R$, apply the same statement with $2R$ in place of $R$. Bounded ordinary constituents of an exact superspin sector are covered by one enlarged $D$ and one common $C_\tau$.

### Radius scale

When $m$ exceeds a fixed sufficiently large constant, $\mathcal E\asymp(bm)^{2/3}$ is allowed. Equations (9)--(12) give the adaptive radius scale

$$
\boxed{
R_A\asymp\min\{n^{2/3},\;n^{3/4}b^{-1/3}m^{1/6}\}
=\min\{n^{2/3},\;n^{3/4}\Omega^{-1/2}\},
\qquad \Omega=b^{2/3}m^{-1/3}.
}
\tag{13}
$$

The notation $\asymp$ here describes the available radius up to fixed sufficiently small constants. It does not claim an optimal boundary of the positive form region.

## Separate Casimir core

For very small third row the unregularized angular Casimir is stronger. Independently of $m$ and of (2), every total ordinary vector supported in $|X|\le R$ obeys

$$
\boxed{q_3[u]\ge\left[\frac{(n-D)_+^2}{2R^2}-B_3R\right]\|u\|^2.}
\tag{14}
$$

In particular, given any actual threshold upper envelope $A>0$, if

$$
R^2\le\frac{(n-D)^2}{8A},\qquad
R^3\le\frac{(n-D)^2}{8B_3},
$$

then

$$
\boxed{q_3[u]\ge\left[A+\frac{(n-D)^2}{4R^2}\right]\|u\|^2.}
\tag{15}
$$

Unlike (11), this statement compares directly to an upper bound on the exact threshold. It needs no positive third row or classical-to-quantum remainder.

For $A\asymp(bm)^{2/3}$ its radius scale is

$$
\boxed{R_C\asymp\min\{n^{2/3},\;n(bm)^{-1/3}\}.}
\tag{16}
$$

Before the common $n^{2/3}$ cap, the adaptive-to-Casimir radius ratio is $m^{1/2}n^{-1/4}$. Thus the adaptive estimate improves the radius only for $m\gg\sqrt n$. Discarding (14) would give a misleadingly small core in the complementary regime.

## Comparison with exterior scales

For $1\le m\le b\le n$, write $E_0=(bm)^{2/3}$. The actual threshold has an upper envelope $A\asymp E_0$, with constants uniform once $m$ is above the fixed fermion cutoff. The geometric complementary condition $R^5\gg E_0^2$ has lower scale $E_0^{2/5}$. In fact the adaptive radius scale alone satisfies

$$
\frac{E_0^{2/5}}{R_A}
\asymp\max\{(bm)^{4/15}n^{-2/3},\ b^{3/5}m^{1/10}n^{-3/4}\}
\lesssim n^{-1/20}.
$$

The two terms are bounded by $n^{-2/15}$ and $n^{-1/20}$ respectively. Thus this geometric lower scale is uniformly below the larger of the two available cores.

Fast occupation and the internal tube radius introduce the larger frequency scale $\Omega=b^{2/3}m^{-1/3}$. The relevant ratios are

$$
\frac{R_C}{\Omega}\asymp
\min\left\{\frac{n^{2/3}}\Omega,\frac nb\right\},
\qquad
\frac{R_A}{\Omega}\asymp
\min\left\{\frac{n^{2/3}}\Omega,\frac{n^{3/4}}{\Omega^{3/2}}\right\}.
\tag{17}
$$

### Combined overlap condition

Take $m\to\infty$ and define the scale representatives without their fixed small constants by

$$
\mathcal R_A=\min\{n^{2/3},n^{3/4}\Omega^{-1/2}\},\qquad
\mathcal R_C=\min\{n^{2/3},nE_0^{-1/2}\},\qquad
\mathcal R=\max\{\mathcal R_A,\mathcal R_C\}.
$$

The larger core can be used at each label: it need not be the same one along an entire family. Put $x=m/\sqrt n$ and $y=b/n$. Since the two uncapped radii have ratio $\sqrt x$, equation (17) gives the exact identity

$$
\boxed{
\frac{\Omega}{\mathcal R}
=\max\left\{y^{2/3}m^{-1/3},\frac{y}{\max\{1,\sqrt x\}}\right\}.
}
\tag{17a}
$$

The first term tends to zero because $m\to\infty$ and $y\le1$. The geometric scale is smaller by the preceding uniform estimate. Consequently the full overlap condition has the equivalent forms

$$
\boxed{
\max\{\Omega,E_0^{2/5}\}=o(\mathcal R)
\quad\Longleftrightarrow\quad
\frac{b}{\max\{n,n^{3/4}\sqrt m\}}\longrightarrow0
\quad\Longleftrightarrow\quad
\frac{b^2}{n^2+n^{3/2}m}\longrightarrow0.
}
\tag{17b}
$$

This is an equivalence for the stated available core scales and exterior lower scales. It does not assert necessity for the spectral conclusion itself. An explicit joining radius is

$$
\boxed{
R_{\rm join}
=\left[\mathcal R\max\{\Omega,E_0^{2/5}\}\right]^{1/2}.
}
\tag{17c}
$$

Under (17b), this radius is asymptotically larger than both exterior scales and asymptotically smaller than $\mathcal R$. Its doubled support radius therefore fits one of the exact-threshold cores (12b) or (15), with the fixed small constants already proved above. In particular the core retains an actual excess $cn^2/R_{\rm join}^2$ over the applicable threshold. Every bounded fermion, parity, and superspin shift preserves (17b), because $n,b,m\to\infty$ and the constants in both cores are uniform.

The simpler condition $\Omega=o(\sqrt n)$ is sufficient: it is equivalent to $b^2=o(n^{3/2}m)$. The combined criterion is strictly larger. It includes every family with $b=o(n)$ and $m\to\infty$, even when $\Omega/\sqrt n$ diverges; when $b\asymp n$, it reduces exactly to $m/\sqrt n\to\infty$. More generally, on every subsequence where $b/n$ is bounded below, (17b) requires $m/\sqrt n\to\infty$. This formulation also covers families that alternate between the Casimir and adaptive regimes.

For example, the alternating choices $(b,m)=(n^{9/10},n^{1/10})$ and $(b,m)=(n,n^{3/4})$ satisfy (17b), although neither $b=o(n)$ nor $m\gg\sqrt n$ holds along the whole family. Rounding to an allowed weight lattice does not change any of these limits.

The [fully anisotropic internal theorem](full-anisotropic-su2-remainder.md#yukawa-absorption-and-occupied-channel) now supplies the all-color lower bound $e_2\ge F-C\Omega_+$ and the actual-threshold occupied comparison $e_2\ge\tau-C(N+1)\Omega_+$. These remove the previously missing internal input at the frequency scale. The uniform exterior construction and slow-channel angular gap remain separate steps from the core calculation here. The following previously completed regime uses the older rough complementary gap instead.

## Separated largest row

Assume a family of ordinary labels satisfies

$$
m\ge m_0,\qquad n\longrightarrow\infty,\qquad
\frac{n}{(1+b)(1+m)}\longrightarrow\infty,
\tag{18}
$$

where $m_0$ is a sufficiently large fixed constant depending only on the finite fermion modules and the fixed tube geometry. No upper bound on $m$ other than dominance is imposed.

The fully anisotropic Gaussian upper bound in [full-anisotropic-su2-remainder.md](full-anisotropic-su2-remainder.md), with its frequency-uniform spherical-function deficit bound, gives an actual signed threshold upper envelope

$$
\tau\le A:=C[(1+b)(1+m)]^{2/3}=o(n^{2/3}).
\tag{19}
$$

One way to remove every frequency-ratio constant is to choose Gaussian frequencies at the shifted scalar charges $p+(9/2)\mathbf1$. The exact Gaussian degree vector then equals that shifted charge plus $d-p$, so its zero-point terms are absorbed in the same negative-quadratic mixture identity. The mean mixture cost is uniformly bounded independently of frequency ratio. This gives a scalar upper remainder $C\Omega_+(p)$; (7) handles the fixed parity and fermion seeds. The coarser envelope (19) follows immediately and is all that is used here.

Choose

$$
R_n=(A n^{2/3})^{1/2}.
\tag{20}
$$

Then $A\ll R_n\ll n^{2/3}$, and the actual core bound (14), on $|X|\le2R_n$, is

$$
\boxed{
q_3[u]\ge\left[\frac{(n-D)^2}{8R_n^2}-2B_3R_n\right]\|u\|^2,
\qquad
\frac{(n-D)^2}{8R_n^2}-2B_3R_n\gg A.
}
\tag{21}
$$

Hence this core lies strictly above the exact threshold, uniformly along every family (18). It uses neither a sharp internal lower remainder nor the adaptive estimate.

### Rough internal confinement

The accepted Gauss-free confinement inequality in [charged-su2-semiclassical-lower.md](charged-su2-semiclassical-lower.md#coercivity-before-the-gauss-restriction) states, for each oscillator index $j<\mu_2-M_F$,

$$
q_2^{\rm ung}[v]\ge\frac14\|\nabla v\|^2
+\left(\frac{j+9}{3}-C_F\right)\int |B|\,|v|^2.
\tag{22}
$$

Choose an absolute cutoff $B_*$ so that for $\mu_2\ge B_*$ one can take $j=\mu_2+O(1)$ with the displayed coefficient at least $c\mu_2>0$. The angular Casimir gives $\|\nabla v\|^2\ge c\mu_1^2\int|B|^{-2}|v|^2$ once $\mu_1$ is above a fixed cutoff. Minimizing the two scalar powers of $|B|$ proves

$$
\boxed{e_2(\mu,\text{any color})\ge c(\mu_1\mu_2)^{2/3}
\ge c'\mu_1^{2/3},\qquad \mu_2\ge B_*.}
\tag{23}
$$

There is no angular-ratio assumption in this deduction. The weaker last bound is sufficient for (18).

For an admitted ordinary scalar-vacuum channel, let $\ell$ be its relative harmonic degree and $\mu$ its internal ordinary type. Exact tensor support and the fixed center Clifford module give

$$
\mu_2\ge m-C_0,\qquad \mu_1+\ell\ge n-C_0.
\tag{24}
$$

Choose $m_0\ge B_*+C_0$. If $\ell<n/4$, then $\mu_1\ge n/2$ for large $n$, and (23) gives an internal energy at least $c n^{2/3}$. By (19), its excess above the exact channel threshold is still at least $c'n^{2/3}$. If $\ell\ge n/4$, the ordinary exact threshold is retained in the internal form and the relative angular Laplacian pays $cn^2/R^2$ on an annulus $r\asymp R$. Orthogonal channel decomposition consequently gives the actual slow form bound

$$
\boxed{
q_s[f]-\tau^J\|f\|^2
\ge c\min\{n^{2/3},n^2/R^2\}\,\|f\|^2.
}
\tag{25}
$$

The older actual compression estimate $QHQ\ge R/C-1$ from [high-spin-exterior-barrier.md](high-spin-exterior-barrier.md#threshold-relative-complement-gap) is already a gap of order $R$ above every energy at most $A$ on $R\ge cR_n$, because $R_n/A\to\infty$. Thus (18) supplies a core, a relative angular/internal gap, and a complementary gap without invoking the sharp occupied internal estimate. The completed [separated first-row gluing theorem](separated-first-row-gluing.md) combines these inputs with the established diagonal/off-diagonal cancellation and Clifford reconstruction: for ordinary sectors and exact positive-superspin sectors, on either weight lattice and with either prescribed sign, the spectral bottom equals the sector's own exact threshold and there is no eigenvalue at or below that threshold. No equality between ordinary and superspin thresholds is used.

## Remaining limitation

The new supported estimates apply to arbitrary $m/n\to0$ once the stated finite fermion cutoff is respected. Their overlap with the stated frequency and geometric exterior scales is precisely (17b) when $m\to\infty$. For first two rows comparable and $m\lesssim\sqrt n$, the available core and occupation scales fail to have a wide separation. A sharper quantum core error than $\sqrt n\,\Omega$, or a more precise comparison in the internal-to-relative crossover, would be needed to obtain a wide overlap by that route. This is a limitation of the present estimates, not evidence of binding.

The separate regime (18) bypasses this problem and yields the [completed exclusion theorem](separated-first-row-gluing.md) using only the proven upper envelope and rough confinement. It does not address embedded positive eigenvalues, and no all-rank point-spectrum conclusion is asserted.
