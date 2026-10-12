# First-row threshold stability

Date: 2026-10-12. Status: exact eventual threshold identity deduced from the established channel representation and physical SU(2) compactness, pending independent review. This concerns the actual essential thresholds, not eigenvalues of the full SU(3) operator.

## Result

Fix a dominant lower tail $(b,m,r)$ on one Spin(9) weight lattice. Let $n$ increase by integers, with $n\ge b$. If $m>2$, the actual exact positive-superspin thresholds eventually obey

$$
\boxed{
\tau^W_{(n+1,b,m,r),\chi}
=\tau^W_{(n,b,m,r),-\chi}.}
\tag{1}
$$

If $m>4$, the actual ordinary thresholds obey the same identity:

$$
\boxed{
\tau^J_{(n+1,b,m,r),\chi}
=\tau^J_{(n,b,m,r),-\chi}.}
\tag{2}
$$

Thus either signed threshold is eventually two-periodic in the first row, and the minimum over signs is eventually constant. On the half-integral lattice, both signs of each superspin threshold agree, so (1) makes that threshold eventually constant separately for each sign. Only the two-periodic assertion is made here for ordinary labels.

The onset depends on the fixed tail and actual internal spectral data. The identities do not evaluate their eventual values. No equality of ordinary and superspin thresholds is asserted.

## Finite internal spectral set

For the exact superspin label $\kappa=(n,b,m,r)$, an admitted scalar channel has a physical ordinary SU(2) type $\mu$ and relative harmonic degree $\ell$, with

$$
V_\kappa\subset V_\mu\otimes\mathcal H_\ell,
\qquad \chi=(-1)^\ell.
\tag{3}
$$

The [exact harmonic rule](minimal-channel-orbit.md) implies $\mu_2\ge m$. For $m>2$, all these internal states therefore lie in the entire physical reducing sum $\Pi_{>2}$. Its form inclusion is compact by [internal valley coercivity](internal-valley-coercivity.md).

The [physical parity seed](superspin-parity-seed.md) supplies an admitted internal type within a fixed distance of $(b,m,r,0)$, for each sign and every sufficiently large $n$. Its coordinates are bounded independently of $n$. At fixed tail, there are only finitely many seed types and each has a finite-energy physical test. Thus one constant $T_{b,m,r}<\infty$ bounds all the thresholds under discussion.

Compactness of $H_2|_{\Pi_{>2}}$ implies that its spectral subspace below this constant is finite-dimensional. Let $\mathcal F$ be the finite list of ordinary internal labels and their actual eigenvalues occurring there. The exact channel threshold is attained by the minimum energy among the admitted members of $\mathcal F$; states above the uniform upper bound cannot minimize it.

This finite list is independent of the first row. It includes every possible minimizer, not just the explicit trial labels. No numerical value of an SU(2) energy is needed for the finiteness argument.

## Exact shift of harmonic degree

Fix $\mu\in\mathcal F$, and take $n\ge\mu_1$. The harmonic multiplicity polynomial from [minimal channel orbit](minimal-channel-orbit.md#exact-statement) is

$$
P_{n,\mu}(t)=
t^{D_n}\left[\prod_{i=1}^3\sum_{j=0}^{d_i}t^{2j}\right]
\left[\sum_{j=0}^{2\min(r,\mu_4)}t^j\right],
\tag{4}
$$

provided the common central character and all interlacing conditions hold; otherwise it is zero. Here

$$
D_n=n-\mu_1+|b-\mu_2|+|m-\mu_3|+|r-\mu_4|,
$$

$$
d_1=\mu_1-\max(b,\mu_2),\quad
d_2=\min(b,\mu_2)-\max(m,\mu_3),\quad
d_3=\min(m,\mu_3)-\max(r,\mu_4).
$$

Every interlacing condition and every factor except $t^{D_n}$ is now independent of $n$. Since $D_{n+1}=D_n+1$,

$$
\boxed{P_{n+1,\mu}(t)=tP_{n,\mu}(t).}
\tag{5}
$$

This also holds for an identically absent type. Equation (5) increases every admitted degree by one, with the same multiplicity, and flips its antipodal sign. Choose $n$ above the largest first row in the finite set $\mathcal F$ and above the seed onset. The list of actual internal energies admitted at $(n+1,\chi)$ is then exactly the list admitted at $(n,-\chi)$. Taking minima proves (1).

For half-integral labels, every feasible internal $\mu$ is half-integral, so $\min(r,\mu_4)\ge1/2$. The last factor in (4) supplies both parities whenever the channel is nonempty. Both signs therefore have the same minimum at each $n$, and (1) reduces to eventual constancy.

## Ordinary threshold

The established [ordinary/superspin threshold relation](ordinary-superspin-threshold-relation.md) is

$$
\tau^J_{\lambda,\chi}
=\min_{\kappa:\,V_\lambda\subset F_{256}\otimes V_\kappa}
\tau^W_{\kappa,\chi},
\qquad \lambda_3>4.
\tag{6}
$$

The fixed finite module $F_{256}=44\oplus84\oplus128$ bounds every coordinate difference between $\lambda$ and an admitted $\kappa$ by two. In particular, every superspin in (6) has $\kappa_3\ge m-2>2$, so (1) applies to its fixed lower tail.

We use a simple stable tensor-product fact. For a fixed finite Spin(9) module $F$, the list of constituents and their multiplicities in $V_{(n,b,m,r)}\otimes F$ is eventually obtained from one fixed finite list by adding one to every first row when $n$ increases by one. To see this directly, multiply the Weyl numerator of $V_\lambda$ by the finite weight character of $F$. The coefficient at a dominant $\eta+\rho$ is

$$
\sum_{w\in W(B_4)}\det(w)\,
\dim F_{\eta+\rho-w(\lambda+\rho)}.
\tag{7}
$$

Every potentially occurring $\eta$ differs from $\lambda$ by a bounded coordinate amount. For large $n$, any signed permutation that moves or reverses the first coordinate makes a component of the subscript in (7) grow without bound, outside the finite weight set of $F$. The remaining Weyl elements fix the first coordinate with positive sign. For them the subscript, and hence its weight multiplicity, is unchanged when both $\lambda_1$ and $\eta_1$ increase by one. Dominance in the first row is automatic beyond a fixed onset; dominance among the lower rows is unchanged. This proves the assertion, including lower-row ties.

Since $F_{256}$ is self-dual, the set in (6) is the constituent set of $V_\lambda\otimes F_{256}$. It therefore consists, eventually, of a fixed finite list of superspin tails and first-row offsets. Apply (1) to each member and take the minimum in (6). This proves (2).

For half-integral ordinary labels, the constituents in (6) can be integral or half-integral because $F_{256}$ contains both central characters. Consequently the last simplification to separate sign constancy does not follow from the superspin half-integral case alone; only the two-periodic identity (2) is used for ordinary labels.

## Use and limitation

The theorem makes the fixed-tail first-row limit a finite internal spectral minimization, with an exact sign shift, rather than an uncontrolled threshold asymptotic. Combined with [low-third-row separated gluing](low-third-row-separated-gluing.md), it identifies the constant or alternating threshold above which a sufficiently large first row has no threshold or subthreshold eigenstate, within that theorem's respective angular ranges.

The internal finite set and its energy values still depend on the fixed tail. This argument neither treats $b\to\infty$ at fixed $n/b$ nor determines the actual finite matching matrix above threshold.
