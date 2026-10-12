# Rectangular subthreshold exclusion

Date: 2026-10-12. Status: a new complete global deduction from the local estimates listed below, pending independent review. The actual complementary gap is proved in [actual-threshold-complement-gap.md](actual-threshold-complement-gap.md). For every sufficiently large ordinary Spin(9) rectangle $(k,k,k,k)$, the full SU(3) spectral bottom equals its $2+1$ essential threshold and is not an eigenvalue. There is no subthreshold spectrum in that sector. The result makes no assertion about positive embedded eigenvalues above that threshold.

## Local input

Let $H=h_3$, let $\lambda_k=(k,k,k,k)$ with integer $k$, and write

$$
\tau_k=\inf\sigma_{\mathrm{ess}}(H|_{\lambda_k})
=\tau^{2+1}_{\lambda_k}.
$$

The equality is the established [ordinary exterior-threshold theorem](su3-exterior-threshold.md). The [rectangular remainder](su2-angular-remainder.md) and [explicit ordinary upper bound](threshold-relative-occupation.md) give

$$
\tau_k=C_*k^{4/3}+O(k^{1/3}),
\qquad C_*=9\,2^{-4/3}.
\tag{1}
$$

Fix sufficiently small tube widths, independent of $k$. On a $2+1$ product tube with center radius $r\asymp R$, let $J$ be the normalized cut covariant fast embedding, $P=JJ^*$, and $Q=1-P$. The slow base is an annulus in the center radius, with an internal cutoff $|B|<\delta r$. The fast fiber has its own fixed tube boundary. This is the domain used for the local Dirichlet charge and projection. It is not an annulus imposed only on the total ambient radius.

The local inputs are:

* The [actual complementary form theorem](actual-threshold-complement-gap.md), with the [exact kinetic comparison](intrinsic-tube-kinetic-comparison.md), proves

    $$
    QH_{\lambda_k}Q\ge\tau_k+cR
    \tag{2}
    $$

    whenever $R\ge Kk^{1/3}$ and $R^5\ge K(\tau_k+R)^2$, with constants uniform in $k,R$.

* The projection preserves the local charge form domain and the ordinary type. The [covariant diagonal and charge bounds](covariant-channel-diagonal-form.md) hold, as does the raw complementary defect bound used in the [rectangular charge-map Schur identity](supersymmetric-schur-identity.md#restricted-input-and-unrestricted-output).

* The slow ordinary coefficient has its exact threshold and relative angular barrier:

    $$
    q_s[f]\ge\tau_k\|f\|^2+\frac{b k^2}{R^2}\|f\|^2
    \tag{3}
    $$

    for all sufficiently large $k$. The [angular channel bound](high-spin-exterior-barrier.md) gives relative degree at least $k-8$; $r\asymp R$ gives (3). The covariant extraction preserves the genuine ordinary action. No superspin transfer is inserted into (3).

These are established local inputs, including the full-operator estimate (2). The conclusion follows by combining them with the previously proved core, singleton, and noncommuting estimates.

## Annular Schur form

Use one physical charge restricted only on its ordinary input sector. Its output is the full physical space. This is essential: a single charge need not preserve the ordinary sector. The rectangular Schur identity handles this input/output distinction and uses the complementary inverse only in the original ordinary sector.

Put $E=\tau_k$ and $h=1+\tau_k/(cR)$. Under (2), the diagonal, retained off-diagonal, and raw complementary estimates imply

$$
\mathfrak f_{\lambda_k,\tau_k}[f]
\ge(1-C R^{-3}h)q_s[f]
-\tau_k\|f\|^2-C hR^{-2}\|f\|^2.
\tag{4}
$$

Here the retained graph operator can be $H_2+T_{\rm center}+1$. Including center derivatives in this graph changes only the small relative coefficient in (4). An internal-only graph estimate is unnecessary.

Write

$$
d[f]=q_s[f]-\tau_k\|f\|^2
\ge b k^2R^{-2}\|f\|^2.
$$

The scalar loss in (4) is bounded by

$$
C\left(R^{-2}+\tau_kR^{-3}+\tau_k^2R^{-4}\right)\|f\|^2.
\tag{5}
$$

Choose the joining radius

$$
R_k=k^{3/5}.
\tag{6}
$$

For any fixed lower comparability constant $a>0$, uniformly in $R\ge aR_k$,

$$
R^{-3}h=o(1),
\qquad
\frac{1+\tau_k/R+\tau_k^2/R^2}{k^2}=o(1).
\tag{7}
$$

Equations (3)--(7) therefore give

$$
\mathfrak f_{\lambda_k,\tau_k}[f]\ge\frac12d[f]
\tag{8}
$$

for all sufficiently large $k$, uniformly over these annuli.

## Recovering the full norm

Schur positivity alone is not yet a lower bound in the norm of the full annular vector. Write $u=Jf+g$, $g\in Q\mathscr H_{\lambda_k}$, and let $g_*(f)$ be the minimizing complementary vector. Exact square completion gives

$$
q_H[u]-\tau_k\|u\|^2
=\mathfrak f_{\lambda_k,\tau_k}[f]
+\|(L_0-\tau_k)^{1/2}(g-g_*(f))\|^2.
\tag{9}
$$

The same charge estimates used in (4), together with $\|(L_0-\tau_k)^{-1/2}\|\le(cR)^{-1/2}$, give

$$
\|g_*(f)\|^2
\le C h\left(R^{-4}q_s[f]+R^{-3}\|f\|^2\right).
\tag{10}
$$

This estimate uses the full slow form and makes no spectral cutoff on $f$.

Set

$$
\omega_k(R)=\min\{R,k^2/R^2\}.
$$

Using $\omega_k(R)\le R$, $\omega_k(R)\le k^2/R^2$, and (3), equations (7) and (10) imply

$$
\begin{aligned}
\omega_k(R)\|g_*(f)\|^2
&\le C\left[hR^{-3}
+h\left(\tau_kR^{-4}+R^{-3}\right)\right]d[f]\\
&=o(1)d[f].
\end{aligned}
\tag{11}
$$

The largest additional term here is $\tau_k^2/R^5$, which is $O(k^{-1/3})$ at (6). Thus (11) holds uniformly on all larger annuli. Also $\omega_k(R)\|f\|^2\le b^{-1}d[f]$.

Since $\|g\|^2\le2\|g-g_*\|^2+2\|g_*\|^2$, equations (2), (8), (9), and (11) yield the actual local norm bound

$$
\boxed{
q_H[u]-\tau_k\|u\|^2
\ge c_1\omega_k(R)\|u\|^2,
\qquad R\ge aR_k,
}
\tag{12}
$$

with $c_1>0$ independent of $k,R$. This is the quantitative margin needed to pay the annular IMS error.

## Core and other exterior region

The [angular matching core](angular-matching-core.md) gives, on every vector of ordinary type $\lambda_k$ supported in $|X|\le c_0k^{2/3}$,

$$
q_H[u]-\tau_k\|u\|^2\ge d_0k^{2/3}\|u\|^2
\tag{13}
$$

for a sufficiently small fixed $c_0$. Since $R_k=o(k^{2/3})$, this applies to a core cutoff supported in $|X|\le2R_k$ for large $k$.

On a regular three-singleton annulus, the existing [actual number bound](regular-singleton-occupation.md), equation (3), is

$$
q_H[u]\ge R\left[\frac{k-16}{C_\delta}-1\right]\|u\|^2.
\tag{14}
$$

For $R\ge aR_k$, the right side exceeds $\tau_k\|u\|^2$ by at least $c_2kR\|u\|^2$ for large $k$. The noncommuting region in the same note has

$$
q_H[u]\ge(c_\delta R^4-CR)\|u\|^2,
\tag{15}
$$

whose excess above $\tau_k$ is at least $c_3R^4$. These are already full-operator inequalities; no fast-vacuum replacement is made there.

## Invariant gluing

Use a smooth squared radial partition into the core and exterior, with transition at $R_k$. In the exterior use the invariant shape partition of [regular-singleton-occupation.md](regular-singleton-occupation.md#invariant-partition-and-noncommuting-boundary). All multipliers preserve ordinary type and physical gauge invariance.

For the $2+1$ components, choose annuli in the slow center radius of the intrinsic tube. This radius is uniformly comparable to $|X|$ and has bounded ambient derivative there. Each localized vector is supported in a smaller product tube, and the local Dirichlet domain used in (2) may be enlarged by fixed width and annular-ratio factors. The projection need only preserve this enlarged product domain; it need not preserve an unrelated ambient radial cutoff. The other components can retain ambient radial annuli. Bounded overlap gives an IMS cost bounded by $C_\delta R^{-2}$ on each exterior piece and $C_\delta R_k^{-2}$ at the core transition.

These costs are uniformly absorbed by (12)--(15), because

$$
\frac{\omega_k(R)}{R^{-2}}
=\min\{R^3,k^2\}
\ge\min\{a^3k^{9/5},k^2\}\longrightarrow\infty.
\tag{16}
$$

The core margin (13) absorbs its transition cost as well. A locally finite partition can first be applied on the compact physical form core and then extended by closure. The positive lower margins define a bounded positive invariant weight after truncating that weight above by one. Hence the resulting form inequality has the strict consequence

$$
q_H[u]-\tau_k\|u\|^2>0
\qquad\text{for every nonzero }u\in D(H^{1/2})\cap\mathscr H_{\lambda_k}.
\tag{17}
$$

In particular,

$$
\boxed{
\sigma(H|_{\lambda_k})\cap(-\infty,\tau_k)=\varnothing,
\qquad
\ker(H|_{\lambda_k}-\tau_k)=\{0\}
}
\tag{18}
$$

for all sufficiently large integers $k$. Together with the already established essential threshold, the spectral bottom then equals $\tau_k$ and is not an eigenvalue.

This conclusion concerns the ordinary rectangle. It does not identify the exact superspin threshold of each ordinary constituent, exclude embedded eigenvalues above $\tau_k$, or control all angular types. It therefore cannot by itself decide the original all-rank unbounded-positive-point-spectrum assertion.
