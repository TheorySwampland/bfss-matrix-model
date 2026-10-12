# SU(3) low-row ordinary branch

Date: 2026-10-12. Status: exact physical Cartan-vacuum representation criterion, pending independent review. The unit [ENTRY.md](../ENTRY.md), current [STATUS.md](../STATUS.md), and [nineteenth batch](../output/batch-019.md) were read. The criterion includes both weight lattices, both canonical conjugation signs, and every finite first and second row. It identifies the zero-threshold channel algebra; exclusion of other low-energy mechanisms is a separate operator input.

## Result

Let $\lambda=(n,b,m,r)$ be any dominant ordinary Spin(9) weight, on either common integral or half-integral lattice. Let $\mathscr V_0$ be the physical three-singleton Cartan channel with all fast oscillators in their scalar vacuum and with the full two-Cartan slow Clifford module. Then

$$
\boxed{
\operatorname{Hom}_{\operatorname{Spin}(9)\times\langle C\rangle}
(V_\lambda\otimes\chi,\mathscr V_0)\ne0
\quad\Longleftrightarrow\quad
\begin{cases}
m+r\le4,\\
\chi=(-1)^{n+b}\ \text{if }(m,r)=(4,0).
\end{cases}
}
\tag{1}
$$

The second line imposes a condition only on the displayed integral boundary. Every other admitted weight has both signs. There is no large-$b$ hypothesis and no additional exception at $n=b$ or $b=m$.

For the low rows, the complete table is:

| Lattice | Third row $m$ | Fourth rows admitting the vacuum | Conjugation sign |
| --- | --- | --- | --- |
| Integral | $0$ | $r=0$ | Both |
| Integral | $1$ | $r=0,1$ | Both |
| Integral | $2$ | $r=0,1,2$ | Both |
| Integral | $3$ | $r=0,1$ | Both |
| Integral | $4$ | $r=0$ | Only $(-1)^{n+b}$ |
| Half-integral | $\tfrac12$ | $r=\tfrac12$ | Both |
| Half-integral | $\tfrac32$ | $r=\tfrac12,\tfrac32$ | Both |
| Half-integral | $\tfrac52$ | $r=\tfrac12,\tfrac32$ | Both |
| Half-integral | $\tfrac72$ | $r=\tfrac12$ | Both |

Every dominant lower tail not displayed fails the criterion. In particular, some sectors with $2<m\le4$ already fail it, either because $m+r>4$ or because their sign is the forbidden one at $(4,0)$.

## Generic Cartan fiber

Use mass-normalized Cartan coordinates $C\in\mathbb R^{9\times2}$ of rank two, and let $K=\operatorname{Spin}(7)$ fix its oriented spatial plane pointwise. The fast vacuum is even, spatially scalar, and has the canonical conjugation lift fixed in [Cartan fast cost](su3-cartan-fast-cost.md#conjugation-sign). The remaining fiber is

$$
E=F\widehat\otimes F,\qquad F=44\oplus84\oplus128.
\tag{2}
$$

Here $44\oplus84$ is even and $128$ is odd. Under $K$,

$$
F|_K=27\oplus35\oplus2\cdot21\oplus3\cdot7\oplus3\cdot1
\oplus2\cdot48\oplus4\cdot8.
\tag{3}
$$

The last two terms are half-integral and odd. The complete support of $E$ is

$$
V_\nu\subset E|_K
\quad\Longleftrightarrow\quad
\nu_1+\nu_2\le4,
\tag{4}
$$

on either dominant Spin(7) weight lattice. The finite multiplicities below give a certificate of this support rather than relying only on a highest-weight estimate.

Exact two-step branching from Spin(9) through Spin(8) says that $\nu=(u,v,w)$ occurs in $V_\lambda|_K$ precisely when

$$
n\ge u\ge m,\qquad b\ge v\ge r,\qquad m\ge w,
\tag{5}
$$

with the same weight lattice. Equations (4)–(5) prove the necessity of $m+r\le4$. For sufficiency choose

$$
\nu=(m,r,0)\quad\text{on the integral lattice},
\qquad
\nu=(m,r,\tfrac12)\quad\text{on the half-integral lattice}.
\tag{6}
$$

These choices satisfy (5) for every dominant $n,b$, including their smallest permitted values.

## Refined finite character

Let $g\in\operatorname{Spin}(9)$ be a spatial rotation by $\pi$ in the Cartan plane. Its square is the nontrivial central element. The combined operation $J=Cg$ fixes the chosen Cartan point and commutes with $K$. On one slow factor, $J$ is slow fermion parity times the spatial action of $g$. Its character is

$$
Q=27+35-2\cdot21-7+3\cdot1.
\tag{7}
$$

The spinorial terms have zero $J$ trace: their opposite half-integral plane weights pair the eigenvalues $+i$ and $-i$. Thus the ordinary character of the double fiber is $(F|_K)^2$, its integral $J$-twined character is $Q^2$, and its half-integral $J$-twined character vanishes.

For clarity, all integral multiplicities are listed here. Orthogonal Spin(7) highest weights label the first column.

| $\nu$ | Ordinary multiplicity | $J$ trace | $J=+1$ | $J=-1$ |
| --- | ---: | ---: | ---: | ---: |
| $(0,0,0)$ | 44 | 16 | 30 | 14 |
| $(1,0,0)$ | 77 | $-7$ | 35 | 42 |
| $(1,1,0)$ | 81 | $-15$ | 33 | 48 |
| $(1,1,1)$ | 75 | 11 | 43 | 32 |
| $(2,0,0)$ | 45 | 9 | 27 | 18 |
| $(2,1,0)$ | 49 | 1 | 25 | 24 |
| $(2,1,1)$ | 45 | $-3$ | 21 | 24 |
| $(2,2,0)$ | 10 | 6 | 8 | 2 |
| $(2,2,1)$ | 9 | $-3$ | 3 | 6 |
| $(2,2,2)$ | 1 | 1 | 1 | 0 |
| $(3,0,0)$ | 10 | $-2$ | 4 | 6 |
| $(3,1,0)$ | 9 | $-3$ | 3 | 6 |
| $(3,1,1)$ | 6 | 2 | 4 | 2 |
| $(4,0,0)$ | 1 | 1 | 1 | 0 |

The half-integral table is:

| $\nu$ | Ordinary multiplicity | $J=+i$ | $J=-i$ |
| --- | ---: | ---: | ---: |
| $(\tfrac12,\tfrac12,\tfrac12)$ | 100 | 50 | 50 |
| $(\tfrac32,\tfrac12,\tfrac12)$ | 108 | 54 | 54 |
| $(\tfrac32,\tfrac32,\tfrac12)$ | 56 | 28 | 28 |
| $(\tfrac32,\tfrac32,\tfrac32)$ | 20 | 10 | 10 |
| $(\tfrac52,\tfrac12,\tfrac12)$ | 36 | 18 | 18 |
| $(\tfrac52,\tfrac32,\tfrac12)$ | 16 | 8 | 8 |
| $(\tfrac52,\tfrac32,\tfrac32)$ | 4 | 2 | 2 |
| $(\tfrac72,\tfrac12,\tfrac12)$ | 4 | 2 | 2 |

These tables follow from two finite Spin(7) character products, $(F|_K)^2$ and $Q^2$. They have total even and odd dimensions $32768$ each. In particular, every two-row integral type in (6) has both $J$ signs except $(4,0,0)$; the one-sided three-row type $(2,2,2)$ causes no exception because $(2,2,0)$ is also available for that target tail.

On the multiplicity space $\operatorname{Hom}_K(V_\lambda,E)$, conjugation is the fiber action $J$ composed with the inverse action of $g$ on $V_\lambda$. For integral types both square to $+1$, and for half-integral types both square to $-1$. Fix any nonzero $g$ eigenspace in the chosen $\nu$ component of $V_\lambda$. The two opposite fiber eigenvalues displayed above then give both eigenvalues $\chi=\pm1$ on the intertwiner space. No comparison of finite first-row multiplicities is needed.

## Exceptional boundary

If $m=4$ and $r=0$, equations (4)–(5) force

$$
\nu=(4,0,0).
\tag{8}
$$

The finite table gives only $J=+1$. On the full $\nu$ multiplicity inside $V_{(n,b,4,0)}$, the plane inversion $g$ acts as

$$
g=(-1)^{n+b}.
\tag{9}
$$

One direct proof uses the orthogonal tensor realization. The target has total tensor degree $n+b+4$ and at most three rows. The canonical orthogonal extension of the transverse harmonic type $(4,0,0)$ has transverse degree four modulo two. Its determinant-associated O(7) extension would require a column of height six, so it cannot occur in this at-most-three-row restriction. Hence the number of Cartan-plane tensor indices has parity $(n+b+4)-4=n+b$, proving (9). Metric contractions change degree only by two and do not alter the conclusion.

The restriction multiplicity is $n-b+1$, and every copy has the same sign (9). Combining it with the positive fiber sign proves that precisely $\chi=(-1)^{n+b}$ survives. This includes $n=b=4$ and every other finite endpoint.

## Physical Weyl action

The preceding argument concerns the fixed ordered Cartan frame. It remains to impose the physical $S_3$ Weyl action. Write the positive-definite Gram matrix as $G=C^tC$. The standard two-dimensional Weyl representation acts by $G\mapsto w^tGw$. Choose a generic $G$ with trivial stabilizer under this finite action, and an open Gram neighborhood whose six Weyl images are disjoint.

Tensor a nonzero Spin(9)/Spin(7) section of the required $(\lambda,\chi)$ type with a smooth Gram bump supported in this neighborhood, then average its physical Weyl translates. The supports are disjoint, so the result is nonzero. The Weyl action commutes with spatial Spin(9) and with canonical conjugation; the fast vacuum is equivariant under the same action. Thus the average retains both the specified spatial type and its sign. Conjugation sends $C\mapsto-C$ and fixes $G$, so it does not exchange the disjoint Gram neighborhoods used for this construction.

No extra stabilizer condition at an equilateral or other symmetric Gram matrix is needed: the generic region is open and supports the entire representation criterion. Conversely, Weyl projection cannot create a type absent before projection. This completes the physical proof of (1).

## Scalar formulation and threshold use

An equivalent description uses the constant Spin(9) module $F\widehat\otimes F$ and scalar functions of the two Cartan vectors. Their orbital Spin(9) types are exactly $(a,c,0,0)$, $a\ge c\ge0$. Simultaneous inversion has scalar orbital sign $(-1)^{a+c}$. The Cartan fermion parity in a total type $\lambda$ is $(-1)^{2\lambda_1}$, because the scalar orbital part is integral. Therefore (1) is equivalent to the finite-tensor support test

$$
V_\lambda\subset F^{\widehat\otimes2}\otimes V_{(a,c,0,0)},
\qquad
\chi=(-1)^{a+c+2\lambda_1}
\tag{10}
$$

for some $a,c$. The fixed Spin(7) calculation evaluates this test for every $n,b$ without an unbounded search over orbital degrees.

For every admitted entry of (1), dilating a smooth generic Cartan shape packet to infinity and inserting the normalized fast vacuum gives the usual actual zero-energy escaping channel. Its angular labels remain fixed, its kinetic and vacuum-variation energies tend to zero, and physical Weyl averaging retains a nonzero norm. Thus every admitted entry has essential threshold zero.

The converse threshold statement also needs the actual exclusion of zero-energy proper-child channels or internal spectral accumulation outside this vacuum support. The representation criterion does not replace that operator argument. It supplies the complete finite algebraic list, with its canonical sign, for that final comparison.
