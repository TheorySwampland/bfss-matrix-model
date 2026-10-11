# SU(2) fourth Yukawa moment

Date: 2026-10-12. Status: exact invariant reduction with a rational matrix certificate; not independently reviewed. This note evaluates a pointwise fermionic contraction and does not assert a spectral bound.

## Result

Use the trace-normalized SU(2) structure constants $f_{abc}=\sqrt2\epsilon_{abc}$ and the normalized constant Gaussian seed $s$ of Spin(9) weight $(3,3,3,0)$. The covariance and Yukawa convention are

\[
C=\langle\theta\theta^t\rangle=I_3\otimes\frac{I_{16}+iJ}{2},\qquad
J=\frac12(\gamma^{12}+\gamma^{34}+\gamma^{56}+\gamma^{123456}),
\]

\[
B(X)=\frac i2\theta^tM(X)\theta,\qquad
M(X)=\sum_{i,a}x_i^a F_a\otimes\gamma^i,\qquad
(F_a)_{bc}=\sqrt2\epsilon_{abc}.
\]

Regard each $x_i$ as a real three-component color column and set

\[
P=\sum_{i=1}^6x_ix_i^t,\qquad
R=\sum_{i=7}^9x_ix_i^t,\qquad
Q=\sum_{p=1}^3(x_{2p-1}x_{2p}^t-x_{2p}x_{2p-1}^t),
\qquad T=\operatorname{tr}P,\quad S=\operatorname{tr}R.
\]

Then the exact pointwise moments are

\[
\mu_2(X)=\langle s,B(X)^2s\rangle=8T,
\]

\[
\boxed{\mu_4(X)=184T^2-24\operatorname{tr}(P^2)
+24\operatorname{tr}(Q^2)+16TS+48\operatorname{tr}(PR).}
\tag{1}
\]

Equivalently, with $Z_{pa}=x_{2p-1}^a+ix_{2p}^a$ and $A=ZZ^\dagger$,

\[
\boxed{\mu_4(X)=184T^2-24\operatorname{tr}(A^2)+16TS+48\operatorname{tr}(PR).}
\tag{2}
\]

Indeed $Z^\dagger Z=P+iQ$, so $\operatorname{tr}(A^2)=\operatorname{tr}(P^2)-\operatorname{tr}(Q^2)$.

Writing $B_k=\partial_kB$ for all 27 real coordinates gives two further exact identities:

\[
\boxed{\Delta_X(B(X)^2s)=288s,\qquad
\sum_k\|\{B_k,B(X)\}s\|^2=4768T+576S.}
\tag{3}
\]

## Invariant reduction

The seed ray is invariant under spatial $U(3)\times\operatorname{Spin}(3)$, acting on the first six and last three coordinates respectively, and under color SO(3). This follows directly because the corresponding spin transformations commute with $J$. Thus $\mu_4$ is an invariant homogeneous quartic polynomial. The active central $U(1)$ forces equal numbers of $Z$ and $\bar Z$ in any monomial.

For four active factors, contraction of the $U(3)$ indices first leaves the color Hermitian matrix $H=Z^\dagger Z=P+iQ$. The three real quartic color contractions are $T^2$, $\operatorname{tr}(P^2)$, and $\operatorname{tr}(Q^2)$. For two active and two passive factors, the two contractions are $TS$ and $\operatorname{tr}(PR)$; the contraction of the antisymmetric $Q$ with the symmetric $R$ vanishes. For four passive factors the only possibilities are $S^2$ and $\operatorname{tr}(R^2)$, but both coefficients vanish: $\mu_2=8T$ implies $B(X)s=0$ whenever $T=0$, and hence $\mu_4=0$ there. Color SO(3) supplies no additional rank-four invariant tensor beyond the three pairings of Kronecker deltas. Consequently the five displayed invariants span $\mu_4$ exactly.

## Trace evaluation

Put $h=iM$. The Gaussian overlap formula in [the dressed trial](yukawa-dressed-trial.md) gives, near $t=0$,

\[
\langle s,e^{tB}s\rangle^2
=\det\bigl(I-C+C e^{-th}\bigr).
\tag{4}
\]

The branch equals one at zero. Expanding half the trace logarithm gives $\kappa_1=0$ and

\[
\kappa_2=\frac12\operatorname{tr}\bigl(Ch^2-(Ch)^2\bigr),
\]

\[
\begin{aligned}
\kappa_4=\frac12\operatorname{tr}\bigl(&Ch^4-4ChCh^3-3Ch^2Ch^2\\
&+12ChChCh^2-6(Ch)^4\bigr).
\end{aligned}
\tag{5}
\]

Since the mean vanishes, $\mu_4=\kappa_4+3\kappa_2^2$. The standalone [certificate](su2_krylov_moment.py) constructs nine exact real symmetric Clifford matrices, checks their anticommutators and $J^2=-I$, and evaluates (5) in rational and Gaussian-rational arithmetic. It uses $48\times48$ matrices, rather than a $2^{24}$-dimensional Fock representation. The following five configurations determine all five coefficients; unlisted coordinates are zero and all listed coordinates equal one.

| Nonzero coordinate | $T^2$ | $\operatorname{tr}P^2$ | $\operatorname{tr}Q^2$ | $TS$ | $\operatorname{tr}PR$ | $\kappa_2$ | $\kappa_4$ | $\mu_4$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $x_1^1$ | 1 | 1 | 0 | 0 | 0 | 8 | $-32$ | 160 |
| $x_1^1,x_3^2$ | 4 | 2 | 0 | 0 | 0 | 16 | $-80$ | 688 |
| $x_1^1,x_2^2$ | 4 | 2 | $-2$ | 0 | 0 | 16 | $-128$ | 640 |
| $x_1^1,x_7^2$ | 1 | 1 | 0 | 1 | 0 | 8 | $-16$ | 176 |
| $x_1^1,x_7^1$ | 1 | 1 | 0 | 1 | 1 | 8 | 32 | 224 |

The invariant matrix is invertible and yields $(184,-24,24,16,48)$, proving (1). This is an exact invariant interpolation certificate, with no numerical integration.

## Derivative contraction

At SU(2), the color tensor already equals its SO(3) average. Hence the full-module [Casimir identity](fermion-seed-casimir.md), equation (7), gives

\[
\mathcal Q:=\sum_kB_k^2=2\mathcal T=720-8C_9-6C_3.
\]

The seed is a color singlet and has

\[
c_9(3,3,3,0)=3\cdot10+3\cdot8+3\cdot6=72.
\]

Therefore $\mathcal Qs=144s$ and, because $B$ is linear, $\Delta(B^2s)=2\mathcal Qs=288s$. This step uses the unaveraged SU(2) identity; the analogous conclusion does not follow from the compressed SO($d$) formula at general rank.

Let $F=B^2s$. Differentiating its squared norm yields

\[
\Delta\mu_4=2\sum_k\|\partial_kF\|^2
+2\operatorname{Re}\langle F,\Delta F\rangle
=2\sum_k\|\{B_k,B\}s\|^2+576\mu_2.
\tag{6}
\]

The ordinary Euclidean Laplacians of the five invariants are

\[
\Delta T^2=80T,\quad
\Delta\operatorname{tr}P^2=40T,\quad
\Delta\operatorname{tr}Q^2=-8T,\quad
\Delta(TS)=18T+36S,\quad
\Delta\operatorname{tr}(PR)=6T+12S.
\]

Thus $\Delta\mu_4=14144T+1152S$. Inserting this and $\mu_2=8T$ into (6) proves the second identity in (3).

## Holomorphic Laplacian identity

Let $P(z)$ be any homogeneous holomorphic polynomial of degree $p$ in the first three complex spatial planes. Then at SU(2) the following vector identity is exact:

\[
\boxed{\Delta_X\bigl(P(z)B(X)^2s\bigr)=(288+32p)P(z)s.}
\tag{7}
\]

To prove it, put $H=M_{12}+M_{34}+M_{56}$ and $D_p^a=B_{2p-1}^a+iB_{2p}^a$. The [seed construction](extremal-fermion-seed.md) shows that the maximum $H$ eigenspace is exactly $\mathbb Cs$, with eigenvalue nine. The vector operators $D_p^a$ raise $H$ by one. Since $D_p^as=0$ and the passive $B_i^as$ vanish, $B(X)s$ has $H$ eigenvalue eight. Thus $D_p^aB(X)s$ lies in $\mathbb Cs$. Its coefficient follows from the exact two-point contraction in that same note:

\[
D_p^aB(X)s=16z_p^a s.
\tag{8}
\]

Holomorphy and $D_p^as=0$ now give

\[
\begin{aligned}
\sum_k(\partial_kP)\{B_k,B\}s
&=\sum_{p,a}(\partial_{z_p^a}P)\{D_p^a,B\}s\\
&=16\sum_{p,a}z_p^a\partial_{z_p^a}P\,s
=16pP s.
\end{aligned}
\]

Use $\Delta P=0$, the product rule, and $\Delta(B^2s)=288s$ to obtain (7). In particular, for the degree-eight polynomial $P=\det(Z_2Z_2^t)^2$, where $Z_2$ contains the first two complex spatial rows,

\[
\boxed{\Delta(PB^2s)=544Ps,\qquad \Delta^2(PB^2s)=0.}
\tag{9}
\]

This identifies the full trace component in its Fischer decomposition, rather than only its projection onto $Ps$.
