# SU(3) low-superspin zero threshold

Date: 2026-10-12. Status: exact signed channel classification and positive boundary-tail asymptotic, pending independent review. The unit [ENTRY.md](../ENTRY.md), current [STATUS.md](../STATUS.md), and [nineteenth batch](../output/batch-019.md) were read. All first-row and second-row boundary cases are included in the zero classification. The fixed-tail energy statement below applies as the second row tends to infinity; it is separate from a nonbinding theorem.

## Exact classification

Write

$$
\kappa=(n,b,m,r),\qquad n\ge b\ge m\ge r\ge0,
$$

on either Spin(9) weight lattice, and let $\chi=\pm1$ be canonical color conjugation. The exact superspin $2+1$ channel threshold, computed with the actual physical SU(2) Hamiltonian, is zero precisely in the following cases.

| Weight lattice | Tail or label | Zero-threshold sign |
| --- | --- | --- |
| Integral | $(m,r)=(0,0),(1,0),(1,1)$, with $\kappa\ne0$ | Both |
| Integral | $\kappa=(0,0,0,0)$ | Only $+$ |
| Integral | $(m,r)=(2,0)$ | Only $(-1)^{n+b}$ |
| Half-integral | $(m,r)=(\tfrac12,\tfrac12),(\tfrac32,\tfrac12)$ | Both |
| Either | Every other label | Neither |

Equivalently, the unsigned condition is $m+r\le2$, with the two signed exceptions displayed above. In particular, all $2<m\le6$ have positive thresholds, and the additional positive low tails are $(2,1)$, $(2,2)$, $(\tfrac32,\tfrac32)$, together with the opposite sign at $(2,0)$. The negative superspin scalar is an isolated finite-label exception.

There is a common constant $g_{\mathrm{miss}}>0$, independent of $\kappa,\chi$, such that every positive threshold obeys

$$
\boxed{\tau^W_{\kappa,\chi}\ge g_{\mathrm{miss}}>0.}
\tag{1}
$$

Each positive threshold is attained by an actual positive SU(2) eigenvalue. The same classification determines zero versus positive actual essential threshold of the positive-energy SU(3) joint restriction; the exterior consequence is explained below.

## Exact recoupling and physical vacuum

The [exact normalized-charge recoupling](low-rank-superspin-channel.md#exact-recoupling-of-an-excited-cluster), with the [canonical fast-line phase](superspin-exterior-threshold.md#color-conjugation-convention), gives

$$
\mathcal M_{2+1}^W
\simeq\mathcal H_2^{\mathrm{ordinary}}\otimes L^2(\mathbb R^9_y),
\qquad H_{\mathcal M}=H_2-\tfrac12\Delta_y,
\qquad C f(y)=f(-y).
\tag{2}
$$

Thus

$$
\tau^W_{\kappa,\chi}
=\inf\left\{\inf\sigma(H_{2,\mu}):
\mathcal H_{2,\mu}\ne0,\quad
V_\kappa\subset V_\mu\otimes\mathcal H_\ell(\mathbb R^9),\quad
(-1)^\ell=\chi\right\}.
\tag{3}
$$

This formula includes the complete child continuous spectrum and its kernel. The outer Clifford module has already been removed, so no further fermion shift is inserted in (3).

Let $\mathscr C_2$ be the physical SU(2) scalar vacuum channel. Its angular representation is

$$
\mathscr C_2\cong
\bigoplus_{j\ \mathrm{even}}\mathcal H_j\otimes(44\oplus84)
\ \oplus\!
\bigoplus_{j\ \mathrm{odd}}\mathcal H_j\otimes128,
\tag{4}
$$

with a common radial multiplicity. Indeed the inner color Weyl action is $x\mapsto-x$ and relative Clifford parity. The supplied [fast-analysis section](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), the compatible-phase paragraph following Lemma `lem:fast-line`, fixes positive overlap with the empty exterior vacuum and proves that block permutations contribute no extra scalar factor. The slow $44$ and $84$ are even, and $128$ is odd. These facts give (4) with its actual physical parity, rather than just its connected Spin(8) character.

## Complete child support

The exact set $\mathcal S_2$ of ordinary Spin(9) labels in (4) is

| Child weight $\mu$ | Allowed first row |
| --- | --- |
| $(a,0,0,0)$ | Even integer $a\ge0$ |
| $(a,1,0,0)$ | Every integer $a\ge1$ |
| $(a,2,0,0)$ | Even integer $a\ge2$ |
| $(a,1,1,0)$ | Odd integer $a\ge1$ |
| $(a,1,1,1)$ | Even integer $a\ge2$ |
| $(a,\tfrac12,\tfrac12,\tfrac12)$ | Every half-integer $a\ge\tfrac12$ |
| $(a,\tfrac32,\tfrac12,\tfrac12)$ | Every half-integer $a\ge\tfrac32$ |

Here is a direct derivation retaining every small-row boundary. Apply the [exact scalar harmonic formula](minimal-channel-orbit.md) to $\mu$ and the fixed slow weight $\sigma$. If

$$
u_i=\min(\mu_i,\sigma_i),\qquad
v_i=\max(\mu_i,\sigma_i),\qquad
D=\sum_i|\mu_i-\sigma_i|,
$$

the harmonic multiplicity polynomial is zero unless $u_i\ge v_{i+1}$ for $i=1,2,3$, and otherwise is

$$
t^D\prod_{i=1}^3(1+t^2+\cdots+t^{2(u_i-v_{i+1})})
\,(1+t+\cdots+t^{2u_4}).
\tag{5}
$$

For $\sigma=(2,0,0,0)$, the inequalities give $\mu=(a,s,0,0)$ with $0\le s\le2$, and the required even harmonic degree is equivalent to $a+s$ even. For $\sigma=(1,1,1,0)$ they give $\mu=(a,1,c,d)$, $0\le d\le c\le1$, with $a-c+d$ even. Their union is the five integral rows in the table.

For $\sigma=(\tfrac32,\tfrac12,\tfrac12,\tfrac12)$, the inequalities give exactly the two half-integral rows in the table. The last factor of (5) is $1+t$, so both consecutive harmonic parities occur, including the required odd one. There are no omitted endpoint exceptions. For example, the ordinary scalar is present, while $(1,0,0,0)$ and $(1,1,1,1)$ are absent from the child scalar continuum.

## Exact outer signed support

Apply the same harmonic rule to the target $\kappa$ and a child $\mu$. Every feasible coupling satisfies

$$
\mu_1\ge b,\qquad\mu_2\ge m,\qquad\mu_3\ge r.
\tag{6}
$$

When $\min(\kappa_4,\mu_4)>0$, both outer harmonic parities occur. When this minimum is zero, the sole parity is

$$
\chi=(-1)^{|\kappa|+|\mu|}.
\tag{7}
$$

The child table and (6) immediately exclude every tail not listed in the result. Sufficiency and the two exceptions follow without an asymptotic assumption on $n,b$.

* For integral $m\le1$, $r=0$, and $\kappa\ne0$, use $\mu=(a,1,0,0)$ with $a\ge\max(b,1)$. Here $n\ge1$, so the exact harmonic inequalities hold, including when $b=0$. Both parities of $a$ occur in the child table, and (7) gives both signs.
* For $\kappa=0$, coupling to a scalar harmonic forces $\mu$ itself to be spherical. The child table then forces even $a$, so only $\chi=+$ occurs.
* For $(m,r)=(2,0)$, (6) forces the child vacuum type $\mu=(a,2,0,0)$ with even $a$. Any such $a\ge b$ satisfies the harmonic inequalities, and (7) is exactly $\chi=(-1)^{n+b}$. The opposite sign is absent.
* For $(m,r)=(1,1)$, choose $\mu=(a,1,1,1)$ with even $a\ge\max(b,2)$. The harmonic inequalities hold even at $n=b=1$, and the positive fourth rows give both signs. This explicitly retains the determinant-associated extension which a naive Spin(7) tensor-parity test can miss.
* For either half-integral tail in the result, choose $\mu=(b,m,\tfrac12,\tfrac12)$. It belongs to the child table, obeys every harmonic inequality, and has positive fourth row. Both signs therefore occur, including at $n=b=m$.

This proves the complete finite signed classification of $\mathscr C_2\otimes L^2(\mathbb R^9_y)$ in the exact recoupling (2).

## Actual zero and positive energy

Every label in $\mathcal S_2$ has actual SU(2) spectral bottom zero. The physical fast-vacuum lift gives arbitrarily distant normalized form packets with energies tending to zero; equivalently, the [complete SU(2) continuous scattering transform](su2-continuous-scattering-transform.md) intertwines the full free representation (4) with the actual continuous subspace. Inserting these actual child packets in (3) proves zero threshold in every displayed zero case.

For the converse, the [child scalar-complement argument](su3-zero-threshold-channel-criterion.md#child-scalar-complement) supplies a stronger statement than separate compactness at each excluded angular type. If $I$ is the actual compact-fast embedding, then

$$
(1-II^*)(H_2+1)^{-1/2}\quad\text{is compact}.
\tag{8}
$$

On the entire physical angular sum

$$
\mathcal H_{\mathrm{miss}}
=\widehat{\bigoplus}_{\mu\notin\mathcal S_2}\mathcal H_{2,\mu},
\tag{9}
$$

equivariance gives $I^*=0$. Restricting (8) therefore makes the form inclusion of (9) compact. Every actual child zero mode is an even rotational singlet by the supplied algebra section, Proposition `prop:singlet-parity`. The singlet already occurs in (4), by contracting a degree-two harmonic with $44$. Thus (9) has zero kernel, and

$$
H_2|_{\mathcal H_{\mathrm{miss}}}\ge g_{\mathrm{miss}}>0.
\tag{10}
$$

If a signed target is absent from the result table, none of its admitted child labels in (3) belongs to $\mathcal S_2$. Consequently (10) proves (1). The known [joint channel coverage](low-rank-superspin-channel.md#occurrence-of-every-label) makes the admitted set nonempty with a finite energy candidate. Compactness of the single sum (9) then makes the infimum an attained positive child eigenvalue. In particular, it cannot approach zero through an unbounded sequence of admitted child angular types.

A child zero mode supplies only $\kappa=(n,0,0,0)$ with $\chi=(-1)^n$. Those channels are already in the table, including $n=0$. No assumption about the number of child zero modes is needed; their singlet property suffices.

## Actual exterior consequence

The regular three-singleton scalar space is a subspace of the free two-center system in which only the transposition of the first pair has been imposed. After exact free normalized-charge recoupling, the latter multiplicity space is precisely (4) tensored with the outer scalar orbital space. Hence an absent signed type in the table is also absent from the exact superspin singleton channel.

Conversely, any occurrence in this two-center space can be confined, in the free momentum representation, to a regular cone where the chosen pair is uniquely closest. Radial momentum cutoffs commute with the free charges and the compact symmetries. Extending over its disjoint $S_3/S_2$ translates with the actual Weyl action gives a nonzero physical three-singleton occurrence of the same exact superspin and conjugation sign. The fast-vacuum phase in (4) ensures that no extra character appears. This is the normalized-charge counterpart of the [nested free-channel extension](su3-zero-threshold-channel-criterion.md#nested-free-channel).

The fixed-positive-energy-window proof of [the superspin exterior theorem](superspin-exterior-threshold.md) therefore applies with the exact signed absence condition replacing its sufficient hypothesis $m>2$. Its local charge comparison has no numerical row assumption. On the missing-singleton sector the extracted pair form is bounded below by the actual value (3), which is positive by (10). Its upper construction uses the attained child eigenvalue. On the zero cases, free or nested-channel form Weyl packets at any prescribed positive total energy, followed by the same normalized-charge transfer and exact joint projection, give all positive essential energies. Internal continuous packets are first approximated in charge norm; the outer separation is then taken larger than their supports. Thus no internal eigenvector at energy zero is required.

The zero edge is controlled by the existing [profile and bounded-sign transfer argument](zero-superspin-edge.md), with its last channel exclusion replaced by (10). Indeed its hypothetical narrow packets at $E_j\downarrow0$ have a finite normalized-charge orbit on the same energy window. The accepted profile exhaustion places that whole orbit beyond $R_j=A_j/\sqrt{E_j}$ with $A_j\to\infty$. The charge-dependent extraction has normalized-charge error $O(\delta)+O_\delta(A_j^{-1})$; only after this bounded-sign comparison is it replaced by the equivariant scalar extraction. Transferring the finite Clifford orbit, or equivalently applying the finite Clifford averaging map, places the retained norm in the same exact signed channel with error tending to $O(\delta)$. The singleton part is zero by the table, and the remaining channel lies in (9), with the uniform gap $g_{\mathrm{miss}}$. The extracted energy tends to $O(\delta^2)$, contradicting this gap as $\delta\downarrow0$. The numerical condition $m>2$ was used only in the final paragraph of that argument to obtain singleton absence and an internal gap; their exact signed replacements above therefore cover every positive case, including $\kappa=0,\chi=-$.

There is also a shorter consequence of the [unrestricted SU(3) positive-point gap](su3-zero-accumulation.md). The fixed-positive-window exterior lower bound excludes positive essential spectrum below (3), and the unrestricted point gap excludes positive eigenvalues near zero. The positive restriction has no zero eigenvector, so zero cannot be an isolated remaining spectral point. Either argument proves the needed zero-edge exclusion. It follows that, for every signed superspin label,

$$
\boxed{
\sigma_{\mathrm{ess}}(H^W_{3,\kappa,\chi})
=[\tau^W_{\kappa,\chi},\infty),
}
\tag{11}
$$

with zero versus positive bottom exactly as classified above. For a positive value, zero is absent from the entire spectrum of this positive-energy restriction. No eigenvalue absence at positive energy follows merely from (11).

## Positive boundary occupation

The positive fixed tails with $m\le2$ are

$$
(m,r)=(2,1),(2,2),(\tfrac32,\tfrac32)
\quad\text{with either sign},
\qquad
(m,r)=(2,0),\quad\chi=-(-1)^{n+b}.
\tag{12}
$$

For each of these the exact physical minimum neutral occupation is $N=2$, for all sufficiently large $b$, uniformly in $n\ge b$. Level zero is excluded by the exact table, and neutrality excludes level one. We give the physical level-two witnesses.

For $(2,1)$, take the pure bosonic fast Spin(8) type $(2,0,0,0)$ and the slow $(1,1,1,0)\subset84$. Their Cartan product is $\beta=(3,1,1,0)$, giving an internal type $\mu=(a,3,1,1)$ with $a=b+O(1)$ after its physical normalizer parity is chosen. For $(2,2)$, use fast $(1,1,0,0)$ with the same slow constituent, giving $\beta=(2,2,1,0)$ and $\mu=(a,2,2,1)$. In both cases $\mu_4=1$, so the same physical internal type supplies both outer parities.

For $(\tfrac32,\tfrac32)$, use fast $(1,1,0,0)$ and slow $(\tfrac32,\tfrac12,\tfrac12,\pm\tfrac12)\subset128$. This gives $\beta_\pm=(\tfrac52,\tfrac32,\tfrac12,\pm\tfrac12)$ and $\mu=(b,\tfrac52,\tfrac32,\tfrac12)$ for sufficiently large $b$. The nonzero last Spin(8) rows are exchanged by the physical normalizer and extend together. Positive fourth rows again supply both signs. These are the same explicit Cartan products as in [the fixed-tail superspin calculation](su3-fixed-tail-superspin-threshold.md), with nonnegative creator exponents at these boundary tails.

The opposite sign at $(2,0)$ needs a separate witness because the earlier one-row formula with exponent $m/2-2$ is unavailable at $m=2$. Choose

$$
\mu=(a,2,0,0),\qquad
a=\min\{j\ge b:j\text{ is odd}\}.
\tag{13}
$$

Here $b\ge2$ implies $a\ge3$. At neutral level two, take the pure bosonic fast $\Lambda^2 8_v\subset8_{v,+}\otimes8_{v,-}$ and the slow $8_v\subset44|_{\operatorname{Spin}(8)}$. Their product contains the Cartan component

$$
\beta=(2,1,0,0),\qquad
8_v\otimes\Lambda^2 8_v=8_v\oplus56_v\oplus160_\beta.
\tag{14}
$$

The fast exterior square has root-exchange sign $-$; the slow vector, represented by $\widehat x\odot u$, also has negative disconnected extension. Thus their product has positive extension. In $V_\mu|_{\operatorname{Spin}(8)}$, the extension sign relative to the canonical orthogonal tensor extension is

$$
(-1)^{|\mu|-|\beta|}=(-1)^{a-1}=+1.
\tag{15}
$$

The physical internal normalizer is therefore satisfied, and the ordinary interlacing with $\beta$ holds.

The sign can also be checked directly. Let $x$ be the inner vector, let $z_\perp$ be the component of the outer vector perpendicular to $x$, and choose a highest complex vector $u$ orthogonal to their plane. Write $v_\pm$ for root bosonic creators along $u$ and $s_\pm$ for those along $\widehat z_\perp$. With $g$ the plane half-turn and $J=Cg$,

$$
Jv_\pm=-v_\mp,\qquad Js_\pm=s_\mp.
$$

Consequently

$$
(v_+s_- -v_-s_+)\otimes(\widehat x\odot u)
\tag{16}
$$

has fast $J=+$, slow $J=-$, and highest Spin(7) type $(2,0,0)$. The physical inner Weyl reflection changes both factors by $-$, so their product is already physical. The outer harmonic multiplicity polynomial for (13) is

$$
t^{|n-a|+b}
\,(1+t^2+\cdots+t^{2(\min(n,a)-b)}),
\tag{17}
$$

Its sole parity is $(-1)^{n+b+a}=-(-1)^{n+b}$, exactly the required sign. The child table excludes level zero for odd $a$, so this level-two minimum is exact. Unlike the other boundary witnesses, (13)–(17) work at every $n\ge b\ge2$.

## Positive boundary energy and selected ordinary match

The uniform lower bound and physical trial theorem in [the actual SU(2) oscillator asymptotic](su2-fixed-tail-oscillator-asymptotic.md) now give, for all four families in (12),

$$
\boxed{
\tau^W_{\kappa,\chi}
=3b^{2/3}+o(b^{2/3}),
\qquad
\tau^W_{\kappa,\chi}\le3b^{2/3}+O(b^{-1/3}),
}
\tag{18}
$$

uniformly in $n\ge b$. Every admitted internal type has $\mu_1\ge b$ and no physical level zero, so the lower bound applies to the entire admitted sum. The witnesses have $\mu_1=b+O(1)$ and bounded lower rows, giving the stated actual upper error. The isolated label $\kappa=0,\chi=-$ has positive threshold by (1); it is not a family with $b\to\infty$, and (18) makes no assertion about its value.

For $\lambda_*=(n,b,m+2,r)\subset44\otimes V_\kappa$, the four boundary correspondences are

| Superspin tail | Selected ordinary tail | Sign |
| --- | --- | --- |
| $(2,1)$ | $(4,1)$ | Either |
| $(2,2)$ | $(4,2)$ | Either |
| $(\tfrac32,\tfrac32)$ | $(\tfrac72,\tfrac32)$ | Either |
| $(2,0)$ | $(4,0)$ | $-(-1)^{n+b}$ |

The [ordinary low-row threshold calculation](su3-low-row-threshold.md#positive-low-tail-coefficient) gives the same one-pair coefficient in every row. Therefore

$$
\boxed{
\tau^J_{\lambda_*,\chi}-\tau^W_{\kappa,\chi}
=o(b^{2/3}),
}
\tag{19}
$$

uniformly in $n\ge b$. This is the threshold input for transferring the selected ordinary compact-core bound from [the low-row analytic extension](su3-low-row-analytic-extension.md). It asserts equality of leading coefficients, not exact equality of the two thresholds. The ensuing exact superspin global comparison is a separate argument.
