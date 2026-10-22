# Asymmetric macro fallback descent

The retained macro fallback can be reduced when **one** ordinary child is sufficiently confined, while its sibling has a residual radius that need not be small. The complete sibling Hamiltonian is nonnegative on its kinematic space by the averaged sixteen-charge identity; independent child Gauss constraints are unnecessary. This gives a native spectral gap on a new asymmetric domain outside the preceding fixed-residual branch.

The gap can be used at a much shorter reference heat time than the earlier exponential-in-$N^2$ estimate. For a fixed positive source threshold and a fixed total residual bound, the resulting transfer works uniformly once the confined child has a sufficiently large **fixed** rank. It does not require that child's rank to exceed $\sqrt N$. A normalized recursion of genuine native domains then accumulates its operator errors by a maximal path budget, retaining the entire terminal cross-covariance.

This is a batch-73 forward result, pending independent review. It does not complete a rank induction or bound the full surviving source. Small-rank children, child radii above the explicit confinement scale, deficient component gaps, and failed operator cuts remain in the fallback. The exact entry was reread in full; only this research unit was accessed, with the forum closed and no partner unit.

## Accepted native comparison

Use

$$
d=N^2-1,\qquad h=d^{-1},\qquad d_k=k^2-1,\qquad N=m+n,\quad m,n\ge2.
\tag{D1}
$$

Inside a true two-cluster spectral slice, write $y_i=r_iD+z_i+W_i$ as in [the actual macro comparison](core-source-quantum-geometry.md), with $W_1=0$ and $z=z^{(m)}\oplus z^{(n)}$. The domain considered here has

$$
X<|r|<2X,\qquad r_1>\theta|r|,\qquad
|z|^2+|W|^2<L^2,\qquad
\tau(z)<M_zL/\sqrt N,\qquad
\tau(W)<M_WL/\sqrt N.
\tag{D2}
$$

The constants $0<\theta<1$, $M_z,M_W>0$ are fixed. The total residual radius $L$ may be any fixed positive value, or may vary subject to the inequalities below. It is not required to lie below the small fixed radius of [the preceding source-transfer theorem](core-macro-residual-transfer.md).

The accepted exact density flattening and native form comparison give

$$
H_{N,\Omega,J}\ge
-\kappa h^2\Delta_r+
H_m^{(\kappa)}+H_n^{(\kappa)}+H_{\rm normal}(r)-E_0,
\qquad H_{\rm normal}(r)\ge-\Delta(|r|).
\tag{D3}
$$

Every ordinary child, its full Fock space, the normal bosonic and fermionic variables, and the residual Gauss condition remain in (D3). The genuine constant fermion-band restriction $J$, if present, inherits the lower form comparison. The negative normal vacuum shift is explicitly included in $\Delta$.

Choose the comparison parameters $\varepsilon=\zeta=L/X$. The fixed constants and conditions (R12)–(R17) of [the preceding calculation](core-macro-residual-transfer.md) imply

$$
\kappa\ge\tfrac12,\qquad
E_0+\sup\Delta\le C_1L+\frac{C_2}{LX}+C_3L^4=:\mathcal E_L,
\tag{D4}
$$

provided $L/X$ is sufficiently small in terms of $\theta,M_z,M_W$. These are only the accepted comparison-error estimates, not the small-residual conclusion of that note. In particular, no requirement $C_1L^3+C_3L^6\ll1$ is imposed here. For a fully specified choice, take

$$
\begin{aligned}
M_*&=(1+\theta^{-1})M_z+M_W,\\
C_\kappa&=1+8M_*^2/\theta^2,\qquad
C_b=1+2M_z^2/\theta^2,\\
\frac LX&\le\min\left\{\frac\theta{2M_z},
\frac1{2\max(C_\kappa,C_b)}\right\},\\
C_1&=8+16\sqrt2+\frac{64}{3\sqrt3}(C_\kappa+C_b),\qquad
C_2=64/\theta^2,\qquad C_3=4M_WM_z.
\end{aligned}
\tag{D5}
$$

Define the comparison budget

$$
B_L=1+\mathcal E_L\ge1.
\tag{D6}
$$

Larger $B_L$ may be used, including a monotone majorant when several residual scales are tested sequentially.

## One confined child and a complete sibling

A point requiring care is positivity of the sibling without its own Gauss constraint. On the full kinematic core, the spinor-averaged canonical identity is

$$
H_k=\frac1{16}\sum_{\alpha=1}^{16}Q_{k,\alpha}^*Q_{k,\alpha}\ge0.
\tag{D7}
$$

This is the accepted identity (12)–(13) in [the block localization calculation](block-localization.md): the nonphysical Gauss term in a single charge square has a gamma coefficient with zero spin trace. Consequently (D7) is valid even when the child's gauge charge is balanced by normal excitations or another tensor factor. Closure and a genuine Dirichlet form restriction preserve this positivity. The same holds for $H_k^{(\kappa)}$, since it is an exact positive dilation of the canonical child operator.

Select either child, of rank $k\in\{m,n\}$, and impose the additional native Dirichlet cut

$$
|z^{(k)}|<r_k,\qquad
r_k=\frac{d_k/d}{2\sqrt{B_L}}.
\tag{D8}
$$

The sibling is only subject to its projection of (D2). Its complete kinematic Hamiltonian is retained. No normal ground-state projection, sibling zero-mode projection, or independent child singlet constraint is used.

In the $9d_k$ Cartesian child coordinates, the genuine Dirichlet boundary and radial integration by parts give

$$
\|\nabla_{z^{(k)}}u\|^2
\ge\frac{81d_k^2}{4r_k^2}\|u\|^2.
\tag{D9}
$$

All remaining coordinates and Clifford states are spectator Hilbert fibers. The correlated domain cuts do not invalidate (D9): extension by zero in this child variable produces a vector supported in its radius-$r_k$ ball. No further gauge slice is introduced inside that child.

The child's parent-normalized Clifford coefficient has norm at most

$$
8\sqrt2\sqrt\kappa\frac{\delta_N}{\delta_k}|z^{(k)}|
=8\sqrt2\sqrt\kappa
\sqrt{\frac{k d_k}{N d}}\,|z^{(k)}|
\le8\sqrt2r_k,
\qquad\delta_j=(j d_j)^{-1/2}.
\tag{D10}
$$

Its quartic is nonnegative. Equations (D8)–(D10) therefore yield

$$
H_k^{(\kappa)}
\ge\frac{81\kappa(d_k/d)^2}{4r_k^2}-8\sqrt2r_k
\ge\frac{81}{2}B_L-4\sqrt2.
\tag{D11}
$$

For the second inequality use $\kappa\ge1/2$, $B_L\ge1$, and $d_k/d\le1$. Applying (D7) to the sibling, retaining the negative normal vacuum shift in (D3), and using (D4) gives

$$
H_{N,\Omega_{k,L},J}
\ge\frac{79}{2}B_L+1-4\sqrt2
\ge32B_L.
\tag{D12}
$$

Thus

$$
\boxed{\quad H_{N,\Omega_{k,L},J}\ge32B_L.\quad}
\tag{D13}
$$

The region (D2), (D8) can have $|z^{(m)}|+|z^{(n)}|$ of order $L$ with $L$ far above the preceding fixed-residual radius: the sibling alone can carry that residual. This is a larger controlled region, not a change of constants in the earlier joint residual ball.

The formula (D8) explains the cost. With the actual child dilation

$$
\lambda_{N,k}^{(\kappa)}=
\kappa^{1/6}(N/k)^{1/6}\sqrt{d_k/d},\qquad
s_{N,k}^{(\kappa)}=
\kappa^{2/3}(d_k/d)(k/N)^{1/3},
\tag{D14}
$$

the confined radius in the child's own normalization is

$$
\rho_k=\frac{r_k}{\lambda_{N,k}^{(\kappa)}}
=\frac{\sqrt{d_k/d}\,(k/N)^{1/6}}
{2\kappa^{1/6}\sqrt{B_L}}
\asymp\frac{(k/N)^{7/6}}{\sqrt{B_L}}.
\tag{D15}
$$

The exact identity

$$
\left(\lambda_{N,k}^{(\kappa)}\right)^2
s_{N,k}^{(\kappa)}
=\kappa(d_k/d)^2
\tag{D16}
$$

shows why this shrinking child radius produces an order-$B_L$ parent gap even for an unbalanced split. A fixed radius in the child's own normalization would not do so.

## Buffered actual macro frame

For a fixed $L,X$, strengthen the harmless separation requirement to $2M_zL<\theta X/2$. The ordered spectrum of the first component then selects at most one macro split satisfying (D2): each internal gap is at most $2M_zL/\sqrt N$, while the cross gap exceeds $\theta X/\sqrt N$. This is the canonical unique-large-gap construction already established in the preceding note and does not require a zero-centered spectral cut.

Fix a rank cutoff $K\ge2$. At that unique split, admit one asymmetric good domain for each child whose rank is at least $K$ and which satisfies (D8). There are at most two overlapping good domains at any point. Introduce the common buffer

$$
\ell_L=c_{\rm buf}
\min\left\{\frac L{\sqrt N},\frac{d_K/d}{2\sqrt{B_L}}\right\}.
\tag{D17}
$$

The first scale pays the absolute operator cuts in (D2), and the second pays every admitted child ball. Strict fractional margins in the displayed cuts give this buffer. The moving-projector estimate from the preceding note bounds the full Cartesian variation of the slice coordinates by a rank-independent constant when $L/X$ is small; thus no extra factor from changing the cluster eigenspace is missing from (D17).

For completeness, an exact normalized row can be formed even when both children qualify. Let $a_{m,+}$ and $a_{m,-}$ be the Cartesian distances to the complements of the two asymmetric good domains for split $m$, with absent domains assigned zero. Distinct splits are disjoint. Set $a_+=\max_m a_{m,+}$ and $a_-=\max_m a_{m,-}$. Choose an angle $\vartheta$ equal to zero for arguments at most one, equal to $\pi/2$ for arguments at least two, and with bounded derivative. Define

$$
\begin{aligned}
\chi_{m,+}&=\sin\vartheta(a_{m,+}/\ell_L),\\
\chi_{m,-}&=\cos\vartheta(a_+/\ell_L)
\sin\vartheta(a_{m,-}/\ell_L),\\
\chi_0&=\cos\vartheta(a_+/\ell_L)
\cos\vartheta(a_-/\ell_L).
\end{aligned}
\tag{D18}
$$

At a point where both signs are nonzero they have the same split index. Therefore

$$
\chi_0^2+\sum_{m,\sigma}\chi_{m,\sigma}^2=1,\qquad
|\nabla\chi_0|^2+\sum_{m,\sigma}|\nabla\chi_{m,\sigma}|^2
\le C\ell_L^{-2}.
\tag{D19}
$$

Every good multiplier has buffer $\ell_L$ in its own domain. The actual fallback domain

$$
\Omega_0^{(L)}=\{\max(a_+,a_-)<3\ell_L\}
\tag{D20}
$$

has the same buffer for $\chi_0$. Intersect these domains with any previously retained native domain when refining its fallback. The old boundary is then shared by both operators; the buffer is required only from the newly added boundary. Native domain restriction preserves (D13).

## Short heat time and rank cutoff

Use one common reference time for the new frame,

$$
\beta_L=\tau/B_L,\qquad\tau>0.
\tag{D21}
$$

The spectral bound (D13) gives

$$
\|e^{-\beta_L H_{N,\Omega_{k,L},J}}\|\le e^{-32\tau}.
\tag{D22}
$$

There is no reason to demand $e^{-cN^2}$ here: the actual source is counted at its positive retention threshold. A smaller error than that threshold is sufficient.

Let $H$ be the actual original native operator at this step, and let $H_j$ be its actual restrictions to the new good and fallback domains. The normalized heat-frame identity and local finite propagation give

$$
\left\|e^{-\beta_LH}-\sum_j\chi_j\mathcal E_j
e^{-\beta_LH_j}\mathcal E_j^*\chi_j\right\|
\le C\beta_Lh^2\ell_L^{-2}
+2\operatorname{erfc}\left(\frac{\ell_L}{2h\sqrt{\beta_L}}\right).
\tag{D23}
$$

Define

$$
\eta_{N,K,L}=
\frac{N}{B_Ld^2L^2}+\frac1{d_K^2}.
\tag{D24}
$$

After absorbing the fixed buffer constants, (D23) is bounded by

$$
\delta_L\le C\tau\eta_{N,K,L}
+C\exp\left[-\frac{c}{\tau\eta_{N,K,L}}\right].
\tag{D25}
$$

Deleting the good part costs at most $e^{-32\tau}I$, since (D19) is exactly normalized. Thus the complete error for one fallback reduction is

$$
\boxed{\quad
\epsilon_L\le e^{-32\tau}
+C\tau\eta_{N,K,L}
+C\exp\left[-\frac{c}{\tau\eta_{N,K,L}}\right].
\quad}
\tag{D26}
$$

No rank-label count, Fock dimension, or scalarized child heat trace enters this bound.

For any fixed target error $\epsilon>0$ and fixed $L>0$, first choose $\tau$ so $e^{-32\tau}<\epsilon/3$, then choose a sufficiently large **fixed** $K$ so the last two terms in (D26) are less than $2\epsilon/3$ for large $N$. The remaining term $N/(B_Ld^2L^2)=O(N^{-3})$ vanishes. Thus $K$ need not grow with the parent rank at a fixed threshold.

For a polynomial target error $o(N^{-p})$, one sufficient regime is

$$
0<p<3,\qquad \tau=C_p\log N,\qquad
K\gg N^{p/4}(\log N)^{1/4},
\tag{D27}
$$

with $C_p$ large enough and fixed $L>0$. The restriction $p<3$ pays the macro operator-cut term in (D24). For varying $L$ or a different target threshold, the exact condition is (D26), not this sufficient specialization.

The source mass scale in the current normalization is $\mathfrak m=d^{-1}N^{-4/3}$. At (D21), $\beta_L\mathfrak m=\tau/(B_LdN^{4/3})$, so these reference times are far shorter than the inverse-mass scale. Their use is compatible with the accepted source retention through monotone temperature reduction. The precise order of that reduction in a recursive frame is given below.

## Inherited ordinary factor

The actual source may carry this rank-$N$ ordinary Hamiltonian inside the complete canonical slow product of a larger rank $M$. Its exact inherited scale and coordinate map are

$$
s_{M,N}=\frac{d_N}{d_M}(N/M)^{1/3},\qquad
\lambda_{M,N}=(M/N)^{1/6}\sqrt{d_N/d_M},\qquad
z=\lambda_{M,N}y.
\tag{D28}
$$

Suppose this is the actual canonical ordinary-product representation, so the slow Hamiltonian is the sum of $s_{M,N}H_N$ and the remaining complete kinematic child and relative-center operators. Their nonnegativity follows from (D7). A total residual Gauss restriction is allowed: the lower bound on the full kinematic product restricts to it. The native asymmetric cut then gives a gap $32s_{M,N}B_L$ in the actual larger-rank units.

Choose its actual reference time and buffer as

$$
\beta_{M;N}=\frac{\tau}{s_{M,N}B_L},\qquad
\ell_{M;N}=\lambda_{M,N}\ell_L.
\tag{D29}
$$

The kinetic matching identity is exact:

$$
\frac{h_M^2}{\lambda_{M,N}^2}=s_{M,N}h_N^2.
\tag{D30}
$$

Consequently the source-transfer error does not acquire an additional dilation loss:

$$
\frac{\beta_{M;N}h_M^2}{\ell_{M;N}^2}
=\frac{\tau h_N^2}{B_L\ell_L^2},\qquad
\frac{\ell_{M;N}^2}{\beta_{M;N}h_M^2}
=\frac{B_L\ell_L^2}{\tau h_N^2}.
\tag{D31}
$$

Thus (D24)–(D27) hold with the ordinary factor rank $N$, not the larger ambient rank $M$. The full additional child and relative variables remain spectator factors in the operator estimate; no trace over them is taken.

The time constraint still has to be checked. The new time must not exceed the time already assigned to this native source node. Compared with the original rank-$M$ inverse-mass time, its dimensionless exponent is

$$
\beta_{M;N}\mathfrak m_M
=\frac{\tau}{B_L M N^{1/3}d_N},
\tag{D32}
$$

which tends to zero for fixed or logarithmic $\tau$ in the present large-rank use. If a preceding reference step has already shortened the time, (D32) alone is insufficient: the stronger inequality $\beta_{M;N}\le\beta_{\rm inherited}$ must be verified. For example, an inherited time of order $d_M$ requires roughly $N\gtrsim M^{1/7}(\tau/B_L)^{3/7}$. The current large ordinary child has rank comparable to $M$ and satisfies this condition, but an unrestricted descent to fixed-rank descendants need not.

This inherited-factor calculation uses the actual canonical ordinary-product source representation. It is not a replacement of the nonlinear full parent Hamiltonian by its children before the native comparison, nor a justification for moving spectral-projector coordinates without their metric terms.

## Native recursion with a path budget

The following operator statement permits repeated refinement of the already-retained fallback. It requires no new mass-form estimate for the intermediate source rows.

Suppose a current native node has a nonnegative Hamiltonian $H_v$, an inherited heat time $\beta_v$, and source row $T_v$. First choose $\beta'_v\le\beta_v$. Functional calculus for this **same already-existing operator** gives

$$
e^{-\beta_vH_v}\le e^{-\beta'_vH_v}.
\tag{D33}
$$

Now apply a normalized scalar frame to that node at the **single common time** $\beta'_v$. Let its operator approximation error be $\delta_v$, let the union of its discarded good branches have heat norm at most $q_v$, and let $J_{vw}$ be the actual supported scalar restriction into each retained child domain. Then

$$
e^{-\beta_vH_v}
\le\sum_{w\ {\rm retained}}
J_{vw}^*e^{-\beta'_vH_w}J_{vw}
+(\delta_v+q_v)I_v,
\qquad
\sum_{w\ {\rm retained}}J_{vw}^*J_{vw}\le I_v.
\tag{D34}
$$

The new rows are $T_w=J_{vw}T_v$, and their inherited times are all $\beta'_v$. At a later refinement, different already-existing native children may independently shorten their inherited times using (D33). This procedure does **not** assert a variable-time version of the scalar heat-frame identity for newly introduced labels. Monotonicity by itself would not justify such a version.

Consider a finite refinement tree. Define the cumulative constants backwards by

$$
E_v=(\delta_v+q_v)+\max_{w\ {\rm retained}}E_w,
\qquad E_w=0\ \text{at terminal nodes}.
\tag{D35}
$$

Induction using the contraction row in (D34) gives

$$
e^{-\beta_{\rm root}H_{\rm root}}
\le\sum_{\ell\ {\rm terminal}}
J_\ell^*e^{-\beta_\ell H_\ell}J_\ell
+E_{\rm root}I,
\tag{D36}
$$

where $J_\ell$ is the exact ordered product of the scalar restrictions along its path. In particular,

$$
E_{\rm root}\le
\max_{\text{retained root-to-terminal paths}}
\sum_{v\text{ on the path}}(\delta_v+q_v).
\tag{D37}
$$

There is no sum over all labels or all nodes. This proof remains valid for noncommuting contraction rows; it uses the operator inequality $\sum_wJ_{vw}^*J_{vw}\le I_v$, not a probabilistic or diagonal-source assumption.

To make the spectral implication explicit, suppose the original retained source factor $\mathsf T$ obeys

$$
\Pi_V\mathsf T^*e^{-\beta_{\rm root}H_{\rm root}}\mathsf T\Pi_V
\ge r\Pi_V,\qquad \|\mathsf T\|\le1.
\tag{D38}
$$

Put $T_{\rm term}=(J_\ell\mathsf T)_\ell$, retain its full covariance

$$
(C_{\rm term})_{\ell\ell'}=
J_\ell\mathsf T\mathsf T^*J_{\ell'}^*,\qquad
F_{\rm term}=\bigoplus_\ell e^{-\beta_\ell H_\ell/2}.
\tag{D39}
$$

The input-Gram lower bound from (D36), followed by min–max and equality of nonzero singular spectra, gives

$$
\boxed{\quad
\dim V\le
N_{[\,r-E_{\rm root},\,\infty)}
\left(F_{\rm term}C_{\rm term}F_{\rm term}\right),
\qquad E_{\rm root}<r.
\quad}
\tag{D40}
$$

All terminal cross blocks remain, as do cross blocks between original outer source labels when those labels are present. The good-branch deletion happens only in the input Gram inequality (D34). There is no claim that deleting output covariance cross blocks is a Loewner comparison.

The same argument starts from the retained fallback count of the preceding batch: use its actual native operator, its actual source row, and its reduced retention threshold as the root in (D38). No new physical eigenstate or mass-form premise is introduced for that fallback coefficient.

## A finite residual-scale descent

Here is an explicit application beyond a single asymmetric test. Fix $L_1<\cdots<L_J$ with every $L_j/X$ satisfying the comparison and unique-gap conditions. Use the monotone error budget

$$
B_j=1+C_1L_j+\frac{C_2}{L_1X}+C_3L_j^4.
\tag{D41}
$$

It dominates the comparison error for every scale $L_j$. Choose a common $\tau$ and use $\beta_j=\tau/B_j$, with $\beta_1$ no larger than the already inherited root time, so the heat times decrease along the retained fallback chain. At step $j$, apply the actual frame (D18) inside the currently retained domain; no other child is discarded. The terminal error is bounded by

$$
\sum_{j=1}^J\left\{
 e^{-32\tau}
+C\tau\left[\frac{N}{B_jd^2L_j^2}+\frac1{d_K^2}\right]
+C\exp\left[-\frac{c}{\tau\eta_j}\right]
\right\},
\qquad
\eta_j=\frac{N}{B_jd^2L_j^2}+\frac1{d_K^2}.
\tag{D42}
$$

For a prescribed total tolerance $\epsilon$, choose $\tau\gtrsim\log(J/\epsilon)$ and $d_K^2\gg J\tau/\epsilon$, as well as the displayed parent-buffer condition. For fixed $J,L_1,\epsilon$, the necessary $K$ is again independent of $N$.

On a strict buffered interior where the spectral macro split, cone, operator cuts, and residual cap at some $L_j$ hold, the terminal source multiplier vanishes if either child with rank at least $K$ satisfies the corresponding strict inner version of

$$
|z^{(k)}|<\frac{d_k/d}{2\sqrt{B_j}}.
\tag{D43}
$$

Therefore a surviving interior branch must either have both admitted children outside these confinement balls or fail one of the geometric hypotheses. This is an actual restriction on the terminal reference source support with the paid threshold error (D42); it is not an assertion that the original eigenvector has zero mass in the removed region.

These domains include configurations allowed by the prefilter scalar-support mechanism already recorded in [the coherent complement calculation](core-coherent-complement-capacity.md). For example, retain a large two-block center, keep one internal child near zero, and allow its sibling to carry a regular traceless commuting tuple of size $L$ in another spatial component. The commutator potential may still vanish while the total residual is outside the old small fixed ball. Adding the existing genuinely peeled color gives the same strict outer-source and depleted-critical-rank support mechanism. All actual filters remain in the source factor in (D38)–(D40); their output support is not inferred from this configuration example. The observation identifies new allowed configurations controlled by the theorem, not a lower source-density bound, heat lower bound, or eigenstate construction.

## Limit of rank recursion

The elementary dilation laws telescope exactly:

$$
s_{N,j}s_{j,k}=s_{N,k},\qquad
\lambda_{N,j}\lambda_{j,k}=\lambda_{N,k},\qquad
s_{N,k}=(d_k/d_N)(k/N)^{1/3}.
\tag{D44}
$$

Thus a fixed normalized descendant gap is seen at the root with weight $s_{N,k}\asymp(k/N)^{7/3}$, before the additional $\kappa$ losses. A sequence of native lower form comparisons would retain its ancestor error sum with those same weights. Already one order-one ancestor error can exceed a mesoscopic descendant's inherited gap. Exact coordinate scaling and an inexpensive scalar heat frame do not repair this loss. The radius (D8) is chosen specifically to compensate it, as (D16) shows.

There is also a Gauss issue in a deeper macro slice of a retained child: the child can carry charge balanced by excited ancestor normal variables. Its gauge-slice generator then contains the spectator charge as well as its own fermion charge. The bounded child Clifford Casimir used in the original single-parent comparison is not by itself a bound on that larger generator. The present result avoids this issue by using the child's Cartesian radial inequality and full kinematic positivity, without introducing a second child gauge slice.

Consequently this note supplies an asymmetric native gap, a controlled reduction of a new part of the actual fallback, and a rigorous normalized source recursion. It does not supply a complete rank induction. A further step needs a new treatment of the surviving larger child radii and charged descendant geometry, or a direct capacity estimate for the terminal operator in (D40). The finite-mass point-spectrum problem remains unresolved.
