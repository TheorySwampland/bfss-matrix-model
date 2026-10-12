# SU(3) low-row ordinary threshold

Date: 2026-10-12. Status: new exact zero-versus-positive classification and positive fixed-tail asymptotic, pending independent review. The unit [ENTRY.md](../ENTRY.md), current [status](../STATUS.md), and [batch 019](../output/batch-019.md) were read. This note resolves the ordinary signed threshold boundary left outside the preceding third-row-greater-than-four theorem. It does not repeat that global nonbinding argument.

## Exact classification

Write an ordinary Spin(9) label as

$$
\lambda=(n,b,m,r),\qquad n\ge b\ge m\ge r\ge0,
$$

with all four entries on one weight lattice, and let $\chi=\pm1$ be canonical color conjugation. Denote the actual essential bottom by $\tau^J_{\lambda,\chi}$. Then

$$
\boxed{
\tau^J_{\lambda,\chi}=0
\quad\Longleftrightarrow\quad
m+r\le4
\ \text{and}\
\bigl[(m,r)\ne(4,0)\ \text{or}\ \chi=(-1)^{n+b}\bigr].
}
\tag{1}
$$

The exceptional tail is integral. Every half-integral zero-threshold type admits both signs. Formula (1) holds at every allowed $n,b$, including $n=b=m$, with no additional finite-label exception. In particular, both signs of the ordinary rotational singlet have zero essential threshold.

If the condition in (1) fails, the threshold is strictly positive and is attained by an actual positive SU(2) child eigenvalue. There is one constant $g_{\mathrm{miss}}>0$, independent of the ordinary label and sign, such that

$$
\boxed{\tau^J_{\lambda,\chi}>0\quad\Longrightarrow\quad
\tau^J_{\lambda,\chi}\ge g_{\mathrm{miss}}.}
\tag{2}
$$

Here is the complete low-row table; entries describe every $n\ge b\ge m$.

| Weight lattice | Third row $m$ | Fourth row $r$ | Zero-threshold sign |
| --- | --- | --- | --- |
| Integral | $0,1,2$ | Every $0\le r\le m$ | Both |
| Integral | $3$ | $0,1$ | Both |
| Integral | $3$ | $2,3$ | Neither |
| Integral | $4$ | $0$ | Only $(-1)^{n+b}$ |
| Integral | $4$ | $1,2,3,4$ | Neither |
| Half-integral | $\tfrac12,\tfrac32$ | Every allowed $r\le m$ | Both |
| Half-integral | $\tfrac52$ | $\tfrac12,\tfrac32$ | Both |
| Half-integral | $\tfrac52$ | $\tfrac52$ | Neither |
| Half-integral | $\tfrac72$ | $\tfrac12$ | Both |
| Half-integral | $\tfrac72$ | $\tfrac32,\tfrac52,\tfrac72$ | Neither |

## Physical representation and operator bridge

The [finite physical branch calculation](su3-low-row-ordinary-branch.md) evaluates the full split channel

$$
\mathscr C_3
=\left[L^2(\mathbb R^9\otimes\mathbb R^2)\otimes F\otimes F\right]^{S_3},
\qquad F=44\oplus84\oplus128,
\tag{3}
$$

with the actual Weyl action and the canonical conjugation lift. On a regular ordered two-frame, the connected stabilizer is Spin(7). Every weight of either finite Clifford factor has first-two-coordinate sum at most two. Thus the fiber can meet $\lambda$ only if $m+r\le4$.

The sufficient Spin(7) type is $(m,r,0)$ on the integral lattice and $(m,r,\tfrac12)$ on the half-integral lattice. Exact interlacing puts it in every $\lambda=(n,b,m,r)$ under consideration, including the smallest allowed first two rows. The finite fiber has both relevant involution eigenvalues on every such type except $(4,0,0)$, where only the positive fiber eigenvalue remains. For $\lambda=(n,b,4,0)$, the plane half-turn acts on its entire $(4,0,0)$ multiplicity by $(-1)^{n+b}$, giving the sign in (1). The half-integral twined character vanishes, so its admitted eigenvalues occur in pairs. Weyl extension over disjoint generic Gram-matrix patches preserves every resulting signed occurrence.

The [actual zero-channel criterion](su3-zero-threshold-channel-criterion.md) proves

$$
\tau^J_{\lambda,\chi}=0
\quad\Longleftrightarrow\quad
\mathscr C_{3,\lambda,\chi}\ne0.
\tag{4}
$$

Its positive direction includes the actual operator issue that a connected character calculation alone cannot settle. Let $\mathcal S_2$ be the ordinary SU(2) types admitted by its physical free scalar channel. The entire complementary angular sum has compact resolvent, by restricting the established compact scalar-extraction complement. It has zero kernel because every SU(2) zero mode is a rotational singlet, and the singlet already occurs in the scalar channel through the degree-two harmonic contracted with the even $44$.

If a physical pair channel admitted any child type in $\mathcal S_2$, its nested split channel would extend by the actual $S_3$ action to a nonzero coefficient in (3). Thus absence of the fully split signed type forces every admitted child into the one compact, zero-free complement. Its common positive gap is $g_{\mathrm{miss}}$. The existing actual exterior extraction then identifies the essential threshold with a positive child point energy. This proves (2) and excludes an infimum approaching zero through infinitely many child angular types. A child zero eigenstate adds no further signed zero channel.

An accompanying [exact character utility](su3-zero-threshold-character.py) computes $V_\lambda\otimes F^{\otimes2}$ by the finite shifted Weyl sum. Equivalently, it tests for a scalar two-row constituent $(a,c,0,0)$ with sign $(-1)^{a+c+2n}$. It uses exact integer arithmetic and handles any individual label; the all-label conclusion (1) is supplied by the stabilizer proof, not by a finite numerical scan.

## Positive low-tail coefficient

Fix a low tail $m\le4,r$ in a positive-threshold case of (1). Put

$$
p_{\lambda,\chi}=
\begin{cases}
1,&(m,r)=(4,0),\quad\chi=-(-1)^{n+b},\\
\left\lceil\dfrac{m+r-4}{2}\right\rceil,&m+r>4.
\end{cases}
\tag{5}
$$

Only $p=1,2$ occur. As $b\to\infty$, uniformly over all $n\ge b$ and the indicated signs,

$$
\boxed{
\tau^J_{\lambda,\chi}
=3p_{\lambda,\chi}^{2/3}b^{2/3}+o(b^{2/3}),
\qquad
\tau^J_{\lambda,\chi}
\le3p_{\lambda,\chi}^{2/3}b^{2/3}+O(b^{-1/3}).
}
\tag{6}
$$

For $m+r>4$, the finite neutral-level argument from [the integral channel branch](su2-fixed-tail-channel-branch.md) applies whenever $p\ge1$: its first-two-coordinate weight bound forces $N\ge m+r-4$, and physical neutrality forces even occupation $N=2p$. Its signed GL(2) constructions on the even and odd boundaries use only $p\ge1$ and dominance; they do not otherwise require $m>4$. Every low-tail integral positive case has $r>0$, so the previous saturated one-row sign exception does not arise there.

For half-integral positive tails, the [outer-even, inner-odd construction](su3-half-integral-channel-branch.md) likewise uses only $p\ge1$, $m\ge r$, and $m+r\le2p+4$. Its outer $44$, inner $128$, and bosonic neutral level $2p$ give a physical internal type with first row in $[b-2,b+2]$, and consecutive outer harmonic degrees give both signs. Thus it covers the low half-integral positive cases in the table without an extra occupation.

At the exceptional integral tail $(4,0)$ and opposite sign, (1) excludes level zero. Level two suffices: use the fast highest transverse $H_2$ component, the $H_1^-$ component of the slow $44$, and the $H_1^+$ component of the slow $84$. Their Cartan product is $H_4$ with negative finite involution eigenvalue, hence total sign $-(-1)^{n+b}$. The same physical inner-Weyl repair and stable lift give an admitted internal type with first row $b+O(1)$ and bounded remaining rows. Consequently its exact minimum is one neutral pair.

The [actual SU(2) oscillator theorem](su2-fixed-tail-oscillator-asymptotic.md) now applies at these exact signed minima. At occupation $N=2p$, its coefficient is

$$
\frac32(\sqrt2N)^{2/3}=3p^{2/3}.
\tag{7}
$$

Its uniform lower estimate covers every admitted internal type, while the physical bounded-tail witness gives the upper estimate with error $O(b^{-1/3})$. The pair-channel threshold identity from (4) then proves (6). No continuation of the positive formula to $p=0$ is used: in that case the threshold is exactly zero by (1).

## Scope

The new classification determines the actual essential bottom's zero or positive status, including every ordinary low-row and sign boundary. Formula (6) supplies the remaining positive low-tail comparison coefficient. Neither result alone excludes a positive eigenvalue below that threshold, at it, or above it. Any such exclusion needs the corresponding actual global comparison; exact positive-superspin thresholds also retain their own separate classification.
