# SU(3) Cartan fast cost

Date: 2026-10-12. Status: exact frozen-fiber representation and cost calculation, pending independent review. The unit [ENTRY.md](../ENTRY.md) was read in full. This note treats ordinary Spin(9) labels $\lambda=(n,b,m,r)$ with $m>4$, $0\le r\le m$, and $n,b$ sufficiently large at fixed $m,r$. It includes the complete two-Cartan fermion module. It does not prove a Born–Oppenheimer approximation, a binding inequality, or a positive eigenvalue.

## Exact oscillator

At a regular rank-two Cartan configuration, let $K=\operatorname{Spin}(7)$ fix the center plane pointwise. Write $B=1\oplus7$, $S=8$, and

$$
A=B_{\rm even}\oplus S_{\rm odd}.
$$

For each oriented root, $A$ is the one-quantum module. Every quantum on the root joining centers $a,b$ has the actual scalar-oscillator energy $r_{ab}=|c_a-c_b|$. The bosonic zero point $8r_{ab}$ and fermionic ground energy $-8r_{ab}$ cancel. The ground line is even, neutral, and spatially scalar. These are the conventions of the authorized [fast analysis](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), with the particle/hole interpretation in [occupied fast fiber](occupied-fast-fiber.md).

Choose cyclic roots $\alpha_1+\alpha_2+\alpha_3=0$, and set

$$
r_* =\min_i r_i,\qquad P=r_1+r_2+r_3.
$$

The complete one-orientation module at occupation $a$ is

$$
H_a=\bigoplus_{f=0}^{\min(a,8)}\operatorname{Sym}^{a-f}B\otimes\Lambda^fS,
\tag{1}
$$

with parity $f\bmod2$. Exact torus neutrality has the unique parametrization

$$
n_i^+=p_i+h_+,\qquad n_i^-=p_i+h_-,
\qquad p_i\ge0,\quad h\in\mathbb Z,\quad h_\pm=(\pm h)_+.
$$

Thus its module, degree, and weighted energy are

$$
\begin{aligned}
\mathscr F_{h,p}&=\widehat\bigotimes_{i=1}^3
\left(H_{p_i+h_+}\widehat\otimes H_{p_i+h_-}\right),\\
N&=2\sum_i p_i+3|h|,\\
E_f&=2\sum_i p_i r_i+|h|P.
\end{aligned}
\tag{2}
$$

In particular there is no neutral degree one. Degree two consists of one opposite-root pair $A^2$ of energy $2r_i$; degree three consists of two oriented triangles, each $A^3$ of energy $P$. Repeated quanta on one orientation require (1), not an unrestricted tensor power of $A$. The full graded decomposition and character certificate are in [Spin(7) neutral oscillator](spin7-neutral-oscillator.md).

For any specified residual Spin(7) type $\nu$, formulas (1)–(2) give an exact minimum-cost prescription:

$$
\mathfrak e(\nu;r)
=\min_{h,p:\ \operatorname{Hom}_K(V_\nu,\mathscr F_{h,p})\ne0}
\left(2\sum_i p_i r_i+|h|P\right).
\tag{3}
$$

Tensoring $\mathscr F_{h,p}$ with the Cartan module below gives the corresponding ordinary-sector prescription. Equation (3) is finite below every fixed energy ceiling because all $r_i>0$. It imposes the actual Bose and Fermi statistics and does not replace a repeated orientation by distinguishable particles.

## Cartan fermion

Let $F=44\oplus84\oplus128$ be one sixteen-real-fermion Clifford module, with $44\oplus84$ even. Direct restriction gives

$$
F|_K=3\cdot1\oplus3\cdot7\oplus2\cdot21\oplus27\oplus35
\oplus4\cdot8\oplus2\cdot48=A^2,
\tag{4}
$$

where the last two terms are odd. The two Cartan colors therefore give

$$
F_{\rm Cartan}=F^{\widehat\otimes2}|_K=A^4.
\tag{5}
$$

Its exact irreducible support is

$$
\boxed{
V_{(u,v,w)}\subset F_{\rm Cartan}
\quad\Longleftrightarrow\quad u+v\le4,
}
\tag{6}
$$

on either dominant integral or half-integral Spin(7) lattice. Integral constituents are even and half-integral constituents are odd. For a finite certificate, the complete multiplicity table is:

| Integral highest weight | Multiplicity | Half-integral highest weight | Multiplicity |
| --- | ---: | --- | ---: |
| $(0,0,0)$ | 44 | $(\tfrac12,\tfrac12,\tfrac12)$ | 100 |
| $(1,0,0)$ | 77 | $(\tfrac32,\tfrac12,\tfrac12)$ | 108 |
| $(1,1,0)$ | 81 | $(\tfrac32,\tfrac32,\tfrac12)$ | 56 |
| $(1,1,1)$ | 75 | $(\tfrac32,\tfrac32,\tfrac32)$ | 20 |
| $(2,0,0)$ | 45 | $(\tfrac52,\tfrac12,\tfrac12)$ | 36 |
| $(2,1,0)$ | 49 | $(\tfrac52,\tfrac32,\tfrac12)$ | 16 |
| $(2,1,1)$ | 45 | $(\tfrac52,\tfrac32,\tfrac32)$ | 4 |
| $(2,2,0)$ | 10 | $(\tfrac72,\tfrac12,\tfrac12)$ | 4 |
| $(2,2,1)$ | 9 | | |
| $(2,2,2)$ | 1 | | |
| $(3,0,0)$ | 10 | | |
| $(3,1,0)$ | 9 | | |
| $(3,1,1)$ | 6 | | |
| $(4,0,0)$ | 1 | | |

Multiplying the exact character in (4) by itself and applying the Spin(7) Weyl denominator yields this table. The two parity dimensions are $32768$ each. In particular (6) retains finite fermion shifts exactly; a boson-only row demand would overestimate the required fast occupation by four.

## Exact branching

For dominant $\lambda=(n,b,m,r)$ and $\nu=(u,v,w)$, the standard two-step restriction through Spin(8) gives

$$
\boxed{
\operatorname{Hom}_K(V_\lambda,V_\nu)\ne0
\quad\Longleftrightarrow\quad
n\ge u\ge m,\quad b\ge v\ge r,\quad m\ge w,
}
\tag{7}
$$

with the same integral or half-integral lattice. To see sufficiency as well as necessity, the intermediate Spin(8) weight $a=(a_1,a_2,a_3,a_4)$ ranges independently over

$$
\begin{aligned}
\max(b,u)&\le a_1\le n,\\
\max(m,v)&\le a_2\le\min(b,u),\\
\max(r,w)&\le a_3\le\min(m,v),\\
-\min(r,w)&\le a_4\le\min(r,w).
\end{aligned}
$$

These intervals are precisely the two interlacing chains, and each is nonempty under (7). All steps have size one on the common lattice. Thus the multiplicity is

$$
[n-\max(b,u)+1]_+
[\min(b,u)-\max(m,v)+1]_+
[\min(m,v)-\max(r,w)+1]_+
(2\min(r,w)+1).
\tag{8}
$$

At fixed $m,r,\nu$, large $n,b$ supply no additional lower row demand. Equations (6)–(7) show that the vacuum coefficient is admitted exactly when $m+r\le4$.

Every one-quantum weight of $B$ or $S$ has the sum of its first two orthogonal coordinates at most one. Every weight of the Cartan module has this sum at most four. Hence every admitted ordinary coefficient at occupation $N$ obeys

$$
\boxed{N\ge d:=m+r-4.}
\tag{9}
$$

Here $d$ is an integer on either weight lattice. More specifically, a fast irreducible constituent of highest weight $\kappa$ capable of coupling to the target must satisfy $\kappa_1\ge m-4$ and $\kappa_1+\kappa_2\ge m+r-4$.

## Minimum weighted cost

Let $N_e$ be the least positive even integer at least $d$, and let $N_o$ be the least odd integer at least $\max(d,3)$. For sufficiently large $n,b$ at the fixed lower rows, the exact frozen ordinary-fiber minimum is

$$
\boxed{
\mathfrak e_\lambda(r)
=\min\left\{N_e r_*,\ P+(N_o-3)r_*\right\}.
}
\tag{10}
$$

This is the unsigned minimum. The signed refinement below computes the additional normalizer action; it is not inferred solely from the Spin(7) characters.

For the lower bound, every even neutral occupation has energy at least $Nr_*$. For odd occupation, (2) has odd $|h|\ge1$, so

$$
E_f\ge P+(N-3)r_*.
$$

The latter inequality uses $P\ge3r_*$. Both expressions increase with $N$, and (9) gives the two lower alternatives in (10).

For attainment, it is enough to exhibit a two-row fast constituent and a Cartan constituent whose Cartan product satisfies (7). The construction below does this even when $m=r$ and on the half-integral lattice.

First, a shortest-edge pattern with $k$ quanta of each orientation has energy $2kr_*$. Its pure-bosonic submodule is

$$
\operatorname{Sym}^k B\otimes\operatorname{Sym}^k B.
$$

It contains every Spin(7) two-row type

$$
(2k-j,j,0),\qquad 0\le j\le k.
\tag{11}
$$

Indeed the corresponding two-row Schur module occurs in the product of the two symmetric vector powers; its traceless highest vector remains a nonzero Spin(7) highest vector. Second, one triangle with $k$ additional pairs on the shortest edge has energy $P+2kr_*$. Its pure-bosonic module includes

$$
\operatorname{Sym}^{k+1} B\otimes\operatorname{Sym}^{k}B\otimes B\otimes B.
$$

The two successive vector factors in the Pieri rule show that this contains every

$$
(2k+3-j,j,0),\qquad 0\le j\le k+1.
\tag{12}
$$

For either candidate degree $N$, set $\epsilon=N-d\ge0$ and $M=m+\epsilon$, so $M+r=N+4$. We seek $\nu=(M,r,\delta)$, where $\delta=0$ or $1/2$ is the target lattice. It satisfies (7) once $n\ge m+2$ and $b\ge m$; the largest possible $\epsilon$ in the two candidates is two, only when $d=1$.

On the integral lattice put $t=\min(r,2)$ and $s=4-t$. The Cartan type $(s,t,0)$ occurs by (6), while

$$
\eta=(M-s,r-t,0)
$$

is dominant, integral, and has two-row size $N$. It therefore occurs in (11) or (12). Its Cartan product with $(s,t,0)$ gives exactly $(M,r,0)$. This includes arbitrarily large equal fixed rows: when $r\ge2$, the Cartan type is $(2,2,0)$.

On the half-integral lattice, if $M-r\ge1$, put $t=\min(r,3/2)$ and $s=4-t$. The Cartan type $(s,t,1/2)$ occurs by (6); the same $\eta$ is a dominant integral two-row type of size $N$. Again (11) or (12), followed by the Cartan product, gives $(M,r,1/2)$.

The only omitted case is $M=r=m$ on the half-integral lattice. Then $\epsilon=0$, $N=d=2m-4$ is odd, and $N=2k+3$ with $m=k+7/2$. Use the triangle-plus-pair pattern. Replace one of its two singleton-edge bosons by a fermion $S$. The remaining bosons contain

$$
(k+1,k+1,0)
\subset\operatorname{Sym}^{k+1}B\otimes\operatorname{Sym}^kB\otimes B.
$$

Its Cartan product with the one fermion is $(k+3/2,k+3/2,1/2)$. A further Cartan product with the available slow type $(2,2,0)$ gives exactly $(m,m,1/2)$. The fermion occurs only once in its orientation, so exterior statistics cause no exclusion. This completes attainment of both candidates in (10), without assuming that repeated creators are distinguishable.

## Triangle comparison

If $d$ is even, the shortest-edge even candidate has degree $d$ and no odd pattern improves its cost. If $d=1$, the pair at degree two costs less than any triangle. If $d\ge3$ is odd, (10) becomes

$$
\mathfrak e_\lambda(r)
=\min\left\{(d+1)r_*,\ P+(d-3)r_*\right\}.
\tag{13}
$$

Thus an odd triangle pattern is strictly cheaper at a fixed Cartan shape exactly when

$$
P<4r_*.
\tag{14}
$$

For example, take $m=7,r=0$. One oriented triangle realizes the admitted type $(7,0,0)$ using the Cartan highest type $(4,0,0)$ and three highest vector bosons. A single neutral pair cannot do so, and every pair-only pattern needs at least four fast quanta. At an equilateral shape the two costs are $3r_*$ and $4r_*$ respectively. This advantage survives the exact Cartan fermion accounting.

It is a fixed-shape oscillator comparison. Optimizing the rank-two center kinetic energy and allowing breakup changes the comparison; the [neutral graph rotation calculation](su3-neutral-graph-rotation-obstruction.md) includes that geometry. No conclusion about actual subthreshold spectrum follows from (14).

## Conjugation sign

Let $g$ be a spatial rotation by $\pi$ in the center plane. Color conjugation $C$ sends a diagonal center configuration to its negative, so $J=Cg$ fixes the ordered center point. This is the extra normalizer action needed in addition to its pointwise Spin(7) stabilizer. On the two Cartan Clifford colors, $C$ is total fermion parity. On the fast vacuum, the canonical exterior convention gives no extra sign: the empty exterior vacuum is color-equivariant, and the fast ground section with positive empty-vacuum overlap used in the authorized fast analysis is transported by $C$ to the ground section at the negative centers. This is the same conjugation convention as in [superspin exterior threshold](superspin-exterior-threshold.md#color-conjugation-convention).

The extra action can be computed without an unspecified phase. Write $q$ for the Spin(2) weight in the center plane. One Cartan factor restricts to Spin(2)$\times$Spin(7) as

$$
\begin{aligned}
F_{\rm even}
={}&27_0\oplus35_0\oplus7_0\oplus1_0
\oplus(7\oplus21)_{+1}\oplus(7\oplus21)_{-1}
\oplus1_{+2}\oplus1_{-2},\\
F_{\rm odd}
={}&(48\oplus8)_{+1/2}\oplus(48\oplus8)_{-1/2}
\oplus8_{+3/2}\oplus8_{-3/2}.
\end{aligned}
\tag{15}
$$

Thus $J$ acts by $e^{i\pi q}$ on an even state and by $-e^{i\pi q}$ on an odd state. Squaring this refined character gives:

| Cartan type | $J=+1$ multiplicity | $J=-1$ multiplicity |
| --- | ---: | ---: |
| $(4,0,0)$ | 1 | 0 |
| $(3,1,0)$ | 3 | 6 |
| $(2,2,0)$ | 8 | 2 |

On $(7/2,1/2,1/2)$, the eigenvalues $+i,-i$ each occur twice. On $(5/2,3/2,1/2)$, each occurs eight times. One compact certificate for the integral trace calculation is

$$
\operatorname{Tr}_{F_{\rm Cartan,even}}(J\,k)
=\left[\operatorname{ch}_K(27\oplus35-7-2\cdot21+3\cdot1)(k)\right]^2.
\tag{16}
$$

The odd single-factor $J$ character vanishes by the paired Spin(2) weights, which explains (16). Ordinary dimensions and the trace determine the displayed two multiplicities. The half-integral constituents have equal $+i,-i$ multiplicities by the same paired weights.

Consequently the minimum even pair construction supplies both conjugation signs except when $r=0$ and $m$ is an even integer. The integral cases with $r=1$ and $r\ge2$ use respectively the Cartan types $(3,1,0)$ and $(2,2,0)$ in the preceding two-row construction. The half-integral cases use the displayed two half-integral Cartan types. When $r=0$ and $m$ is odd, the even rounding slack permits the admitted type $(m,1,0)$: take fast type $(N_e,0,0)$ and Cartan type $(3,1,0)$. A fixed normalizer eigenvalue of the fast factor does not affect the conclusion because both opposite eigenvalues occur in the selected Cartan multiplicity space.

Any nonzero circulation pattern $h$ and its partner $-h$ are distinct and exchanged by actual conjugation. A nonzero ordinary type in either therefore produces both conjugation signs in their direct sum. This applies to the odd candidate in (10), including its fermionic half-integral witness. On a generic scalene shape, Weyl averaging takes place over disjoint labeled patches and removes neither combination. At a symmetric shape an enlarged stabilizer must be imposed; the stated witnesses persist on arbitrarily nearby generic shapes, with arbitrarily close oscillator costs.

### Exceptional even row

Suppose $m\ge6$ is even and $r=0$, and put $d=m-4$. At the saturated degree $N=d$, the first-coordinate bound forces

$$
\nu=(m,0,0),\qquad
\eta_{\rm Cartan}=(4,0,0),\qquad
\kappa_{\rm fast}=(d,0,0).
\tag{17}
$$

All fast creators must be highest vector bosons. For every zero-circulation pattern $h=0$, conjugation interchanges the equal opposite-root occupations, so its fast $J$ eigenvalue is positive. The Cartan factor in (17) also has $J=+1$. On the target multiplicity at $(m,0,0)$, $g$ acts by $(-1)^{n+b}$, throughout the possible $n-b+1$ multiplicity. One way to see this is to use the polynomial orthogonal tensor realization of $(n,b,m,0)$: the plane inversion acts as total tensor parity divided by the parity of the $(m,0,0)$ Spin(7) tensor. The determinant-associated Spin(7) extension would require a column of height six and cannot occur in this at-most-three-row tensor restriction. The available sign at degree $d$ with $h=0$ is therefore exactly

$$
\boxed{\chi_0=(-1)^{n+b}.}
\tag{18}
$$

For instance, $(n,n,6,0)$ has only $\chi=+1$ at the elementary pair degree two. Its restriction multiplicity at $(6,0,0)$ is one.

Both signs are available on a single shortest root at degree $d+2$. Here is a purely bosonic witness, retaining the same Cartan type $(4,0,0)$. Put $p=(d+2)/2\ge2$, let $v_\pm$ be the highest Spin(7) vector creator in each root orientation, and let $s_\pm$ be its in-plane transverse scalar creator. The two vectors

$$
v_+^p v_-^{p-2}s_-^2
\ \pm\
v_-^p v_+^{p-2}s_+^2
\tag{19}
$$

are independent highest vectors of fast type $(d,0,0)$, at balanced occupation $(p,p)$. The two scalar factors contribute an even plane-rotation sign. Hence $J$ interchanges the two displayed monomials and their two combinations have opposite eigenvalues. Tensoring either with $(4,0,0)$ gives the target stabilizer type in (17). This proves the opposite-sign single-edge cost $(d+2)r_*$ without a fermionic multiplicity assumption.

At degree $d+1$, one cycle and $(d-2)/2$ shortest-edge pairs give both signs at cost

$$
P+(d-2)r_*.
$$

Use one scalar creator on a singleton edge of the cycle and highest vector creators for all remaining quanta. The fast highest type is again $(d,0,0)$, and the two cycle orientations are exchanged by $C$. If $d\ge6$, two cycles of one orientation and $(d-6)/2$ shortest-edge pairs instead have degree $d$, highest fast type $(d,0,0)$, and cost

$$
2P+(d-6)r_*.
$$

The two opposite double-cycle orientations supply both signs at this cost. Thus saturation alone does not rule out the opposite sign for a general graph: it rules it out specifically when $h=0$.

These witnesses and (2) determine the exact signed frozen minimum. The sign $\chi_0$ has minimum $dr_*$. For its opposite,

$$
\boxed{
\mathfrak e_{\lambda,-\chi_0}(r)
=
\begin{cases}
\min\{(d+2)r_*,\ P+(d-2)r_*\},&d=2,4,\\
\min\{(d+2)r_*,\ 2P+(d-6)r_*\},&d\ge6.
\end{cases}
}
\tag{20}
$$

Indeed $h=0$ needs $N\ge d+2$; odd $h$ needs odd $N\ge d+1$ and is cheapest at $|h|=1$; nonzero even $h$ needs $|h|\ge2$ and is cheapest at $|h|=2$. Higher circulation cannot reduce the cost because $P\ge3r_*$. For $d\ge6$, the single-cycle candidate is the arithmetic mean of the two entries in the second line of (20). For $d=2,4$, a double cycle has at least six quanta and costs at least the displayed pair candidate.

Equations (10) and (20) are the exact finite-fiber result on both lattices. For all other $(m,r)$, both signs have the unsigned minimum (10). In particular the sign exception does not justify comparing an opposite-sign triangle against the forbidden degree-$d$ pair. Its comparison is against the available degree-$d+2$ pair. The [neutral graph rotation obstruction](su3-neutral-graph-rotation-obstruction.md) makes precisely that signed comparison; an actual quantum threshold or binding theorem requires its additional analytic input.
