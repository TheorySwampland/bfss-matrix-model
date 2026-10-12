# SU(2) closed-channel coercivity

Date: 2026-10-12. Status: new scope extension with a complete argument, pending independent review. The unit [ENTRY.md](../ENTRY.md), current status, and nineteenth batch report were read. This note extends [internal valley coercivity](internal-valley-coercivity.md) from the sufficient cutoff $\mu_2>2$ to the entire ordinary reducing sum with absent physical scalar channel. It then extends ordinary SU(3) first-row nonbinding to every fixed lower tail with positive threshold. No new audit of the existing fast-slice or Schur estimates is claimed.

## Result

Let $H_2$ be the physical SU(2) Hamiltonian with nonnegative closed form $q_2$, and write $B\in\mathbb R^{9\times3}$ and $\rho_B=(1+|B|^2)^{1/2}$. The actual scalar $1+1$ channel is

$$
\mathscr C_2
=\left[L^2(\mathbb R^9_a)\otimes F\right]^{\mathbb Z_2},
\qquad F=44\oplus84\oplus128.
\tag{1}
$$

The Weyl involution combines $a\mapsto-a$ with fermion parity: $44$ and $84$ are even, while $128$ is odd. The neutral fast line adds no character. Define

$$
\begin{aligned}
\mathcal S_2
&=\{\mu:\operatorname{Hom}_{\operatorname{Spin}(9)}
(V_\mu,\mathscr C_2)\ne0\},\\
P_{\rm closed}
&=\sum_{\mu\notin\mathcal S_2}P_{2,\mu}.
\end{aligned}
\tag{2}
$$

The sum is the strong orthogonal sum of physical ordinary isotypic projections. It includes every physical angular type absent from the actual Weyl-equivariant scalar bundle, irrespective of its second row.

There are constants $C,c,g>0$, independent of the angular label and the number of labels in a vector, such that

$$
\boxed{
T_B[u]+V_4[u]+\int\rho_B|u|^2
\le Cq_2[u],
\qquad
u\in P_{\rm closed}\mathcal H_2\cap D(q_2).
}
\tag{3}
$$

The whole restriction has compact resolvent and

$$
\boxed{
H_2|_{P_{\rm closed}}\ge g,
\qquad
H_2|_\mu\ge c\mu_1^{2/3}-C
\quad(\mu\notin\mathcal S_2).
}
\tag{4}
$$

In particular, all physical child types below an energy ceiling $E$ satisfy $\mu_1\le C(1+E)^{3/2}$ on this entire reducing sum. These are physical Gauss-constrained estimates. They are not asserted on charged-color fast coefficients.

For SU(3), fix a lower tail $(b,m,r)$ on either weight lattice and put $\lambda_n=(n,b,m,r)$, $n\ge b$. For either sign $\chi$, write $\tau_{n,\chi}$ for its actual ordinary essential threshold. Then there is $n_0(b,m,r)$ such that

$$
\boxed{
\tau_{n,\chi}>0, n\ge n_0
\quad\Longrightarrow\quad
\inf\sigma(H_{3,\lambda_n,\chi})=\tau_{n,\chi},
\quad
\sigma_{\rm p}(H_{3,\lambda_n,\chi})
\cap(-\infty,\tau_{n,\chi}]=\varnothing.
}
\tag{5}
$$

There is no $m>4$ hypothesis. The proof retains each sign's own threshold. It gives no exact-superspin extension and no exclusion above the threshold.

## Exact scalar contraction

The geometric and analytic inputs are exactly those established in [internal valley coercivity](internal-valley-coercivity.md#source-and-geometry). Near the rank-one commuting cone, use the intrinsic principal-axis coordinates

$$
B=a n^t+Z,
\qquad Zn=0,
\qquad a^tZ=0,
\qquad(a,n)\sim(-a,-n).
$$

The normalized tube is invariant under physical gauge transformations and Spin(9), and its exact orbit-slice density is used. The unique neutral scalar fast line is even and has the actual Weyl transformation law in (1), by the supplied [fast-line lemma](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex). Contraction against its normalized section, after the exact half-density identification and extension by zero outside the tube, defines a bounded map

$$
T_R:\mathcal H_{2,\mathrm{tube},R}\longrightarrow\mathscr C_2.
\tag{6}
$$

This is the global scalar contraction used in the earlier proof, before any noninvariant local frame partition. It intertwines ordinary Spin(9) and descends through the physical gauge action. In particular the residual pair Weyl action is already imposed on its target; replacing that target by an ungraded tensor product would lose part of the present extension.

An intertwiner into a representation with support $\mathcal S_2$ vanishes on the complementary isotypic sum. Hence

$$
\boxed{
T_RP_{\rm closed}=0,
\qquad P_0w=0
\quad\text{for tube-supported }w\in P_{\rm closed}\mathcal H_2.
}
\tag{7}
$$

Here $P_0$ is the fiberwise scalar fast projection in the half-density oscillator space. Its coefficient is $T_Rw$, so the second assertion follows from the first. Both statements hold for the infinite closed sum by boundedness and orthogonal isotypic approximation. This is exact vanishing, rather than small overlap with an approximate scalar section.

The radial and tube cutoffs of the previous proof are invariant, so they preserve $P_{\rm closed}$. A local slow-frame multiplier $\sigma$ need not preserve any ordinary label, but it satisfies

$$
T_R(\sigma w)=\sigma T_Rw=0.
\tag{8}
$$

Thus the finite even slow-frame partition retains fast orthogonality on every chart piece. This is the only representation input required by the annular coercivity argument. Gauge-frame derivatives still act through the same fixed finite Clifford matrices, so they introduce no angular-label-dependent constant.

## Uniform physical form

On an annulus $R<|B|<2R$, the established actual concentration estimate is

$$
\|(1-P_0)w\|
\le C R^{-1/2}\bigl(q_2[w]^{1/2}+\|w\|\bigr).
\tag{9}
$$

Its constant is uniform over localized physical form vectors; no $\mu_2$ occurs in it. Combining (7) with (9), and absorbing the norm term for large $R$, gives $q_2[w]\ge cR\|w\|^2$ on the near part. On the far part the unchanged quartic estimate is $V_4\ge c_\varepsilon R^4$, while $V_F\ge-CR$. The invariant near/far partition and the local slow-frame partition cost only $CR^{-2}$ in IMS. Consequently

$$
q_2[u]\ge c_0R\|u\|^2,
\qquad
u\in P_{\rm closed}\mathcal H_2,
\quad\operatorname{supp}u\subset\{R<|B|<2R\},
\quad R\ge R_0.
\tag{10}
$$

Every constant is the same geometric or finite-Clifford constant as before. The sole change is replacement of the old sufficient representation cutoff by (7).

A radial dyadic squared partition, the charge Leibniz rule and bounded-overlap IMS now yield

$$
\int\rho_B|u|^2
\le C\bigl(q_2[u]+\|u\|^2\bigr).
\tag{11}
$$

For an arbitrary form-domain vector, finite partial sums establish (11) before taking a monotone limit; the radius moment is not a prior assumption. Since the Yukawa matrix is linear,

$$
T_B[u]+V_4[u]
\le q_2[u]+C\int\rho_B|u|^2
\le C'\bigl(q_2[u]+\|u\|^2\bigr).
\tag{12}
$$

The extension from the invariant smooth core uses the same domain argument as the earlier theorem. The projection $P_{\rm closed}$ commutes with the ambient scalar Laplacian and radial cutoffs. It is therefore bounded on every ambient Sobolev space, preserves support in a ball, and maps a smooth compact physical vector to another such vector. Approximation within its range and lower semicontinuity extend (12) to the closed physical form. No gauge-slice boundary condition is introduced.

Equations (11)--(12) give uniform spatial tightness and a uniform ambient $H^1$ bound for every form-bounded sequence in the full reducing sum. Local Rellich compactness in $\mathbb R^{27}$, with its fixed finite fermion fiber, proves compactness of the entire form inclusion.

The ordinary singlet is in $\mathcal S_2$: pair the even $44$ with the even degree-two harmonic tensor $a_i a_j-|a|^2\delta_{ij}/9$ and contract its indices. This is a nonzero physical scalar-channel singlet. The accepted zero-mode singlet theorem therefore puts every physical SU(2) zero mode outside $P_{\rm closed}$. Compact resolvent, nonnegativity and absence of a kernel give a uniform gap $g>0$. Absorbing $\|u\|^2\le g^{-1}q_2[u]$ in (11)--(12) proves (3).

## Angular growth

The ambient angular kinetic estimate, with a fixed fermion shift $D$, holds on each physical ordinary type:

$$
T_B[u]\ge\frac{(\mu_1-D)_+^2}{2}
\int|B|^{-2}|u|^2.
\tag{13}
$$

This is the same type estimate used in [low-third-row separated gluing](low-third-row-separated-gluing.md#physical-internal-estimate). It depends on the fixed fermion representation, not on the old second-row cutoff. Combining it with (3) gives

$$
q_2[u]\ge c_1\int
\left[\frac{(\mu_1-D)_+^2}{|B|^2}+|B|\right]|u|^2.
\tag{14}
$$

For $A\ge0$, $\inf_{t>0}(A^2/t^2+t)=3\,2^{-2/3}A^{2/3}$. Therefore (14) proves the angular estimate in (4), after a fixed adjustment for bounded $\mu_1$. Together with compactness it also bounds the number and labels of child states under any fixed energy ceiling. This conclusion concerns actual physical child states and remains uniform when all closed labels are summed.

## Positive SU(3) threshold

Let $\mathscr C_3$ be the full physical three-singleton scalar bundle, with its actual $S_3$ Weyl action and canonical color conjugation. The [zero-threshold channel criterion](su3-zero-threshold-channel-criterion.md) proves

$$
\tau^J_{\lambda,\chi}>0
\quad\Longleftrightarrow\quad
P_{\lambda,\chi}\mathscr C_3=0.
\tag{15}
$$

It also proves that every child type admitted by the physical scalar $2+1$ channel is then outside $\mathcal S_2$. The exact admission condition is

$$
V_\lambda\subset V_\mu\otimes\sigma\otimes\mathcal H_\ell,
\qquad
\chi=p_\sigma(-1)^\ell,
\qquad
\sigma\in\{44,84,128\}.
\tag{16}
$$

If an admitted $\mu$ were in $\mathcal S_2$, its physical scalar channel could be inserted into (16), and the closest-pair Weyl extension would give a nonzero coefficient in $P_{\lambda,\chi}\mathscr C_3$. Thus the entire unprojected scalar pair coefficient lies in $P_{\rm closed}$ whenever the actual threshold is positive. This conclusion includes both the rotational type and the sign. It would not follow from connected branching alone.

The new coercivity consequently applies to every raw pair coefficient in such a sector, including arbitrarily high internal energies. In particular

$$
\tau^J_{\lambda,\chi}\ge g,
\qquad
q_2[f]\ge\tau^J_{\lambda,\chi}\|f\|^2.
\tag{17}
$$

The latter is the exact admitted internal threshold bound. It does not project a full interacting vector into a fixed child energy or discard an internal complement.

## Fixed-tail upper envelope

For completeness, a uniform upper bound at fixed lower tail does not require extending a high-row parity-seed formula to its lowest-row endpoint. The exact physical channel coverage gives, at one fixed first row $n_*$, a finite-energy physical child witness for each sign. Choose its child type $\mu$, one outer Clifford summand $\sigma$, and one constituent $\eta\subset V_\mu\otimes\sigma$ such that

$$
V_{(n_*,b,m,r)}\subset V_\eta\otimes\mathcal H_{\ell_*}.
$$

For this fixed $\eta$, the [exact harmonic rule](minimal-channel-orbit.md) gives the degree polynomial

$$
P_{n,\eta}(t)
=t^{D_n}\prod_{i=1}^3\left(\sum_{j=0}^{d_i(n)}t^{2j}\right)
\left(\sum_{j=0}^{2\min(r,\eta_4)}t^j\right),
\tag{18}
$$

where

$$
\begin{aligned}
D_n&=|n-\eta_1|+|b-\eta_2|+|m-\eta_3|+|r-\eta_4|,\\
d_1(n)&=\min(n,\eta_1)-\max(b,\eta_2),\\
d_2&=\min(b,\eta_2)-\max(m,\eta_3),\\
d_3&=\min(m,\eta_3)-\max(r,\eta_4).
\end{aligned}
$$

The central character and nonnegativity conditions hold at $n_*$. They continue to hold for $n\ge n_*$, since only $d_1$ varies and it is nondecreasing. The fixed old monomial choices remain available, while $D_{n+1}-D_n$ is odd. Thus each witness persists, with its outer harmonic parity flipping at each unit increase of $n$. The two chosen signs at $n_*$ supply both signs for every subsequent $n$.

Use the same normalized finite-energy child test for each persistent representation, and send the outer radius to infinity. The relative angular kinetic cost tends to zero for each fixed $n$. Taking the maximum of the finitely many witness energies proves

$$
\boxed{\tau_{n,\chi}\le A_{b,m,r}<\infty
\quad(n\ge n_*,\ \chi=\pm1).}
\tag{19}
$$

The bound includes all smallest lower tails admitted by the physical sector. It does not identify the threshold value. On the positive-threshold subsequence, (17) and (19) give one common interval $[g,A_{b,m,r}]$.

## Ordinary first-row gluing

The analytic argument can be stated slightly more generally. There are fixed $\varepsilon,c>0$ and $n_0$ such that a positive-threshold ordinary signed sector $\lambda=(n,b,m,r)$ satisfying

$$
\tau^J_{\lambda,\chi}\le\varepsilon n^{2/3},
\qquad n\ge n_0,
\tag{20}
$$

obeys the global form inequality

$$
\boxed{
q_3[u]-\tau^J_{\lambda,\chi}\|u\|^2
\ge c\int\min\left\{n^{2/3},\frac{n^2}{1+|X|^2}\right\}|u|^2.
}
\tag{21}
$$

The constants are uniform in the lower rows. Their finiteness follows from the already established invariant geometry and actual Schur estimate; no numerical value is supplied.

To prove this, put $G=n^{2/3}$. The angular support in (16) gives

$$
\mu_1+\ell\ge n-2.
\tag{22}
$$

For $\ell<n/4$, (4) and (22) imply $H_2\ge c_2G-C$. Choose $\varepsilon$ small and then $n_0$ large, so this exceeds the exact threshold by $g_1G$. For $\ell\ge n/4$, the center angular kinetic form on a compatible annulus $|y|\asymp R$ is at least $c_3n^2/R^2$. Splitting into these commuting internal/angular blocks gives

$$
q_s[f]\ge\left[\tau^J_{\lambda,\chi}
+\beta\min\{G,n^2/R^2\}\right]\|f\|^2
\tag{23}
$$

for a fixed $\beta>0$. The proof uses (17) on every block and spends a small fraction of the low-$\ell$ internal excess. It applies to the raw physical scalar coefficient on all admitted child energies.

Choose a small fixed $\delta>0$ and join at $R_*=\delta G$. The ambient centrifugal estimate, $V_4\ge0$ and $V_F\ge-C_F|X|$ imply on $|X|\le2R_*$

$$
q_3[u]\ge
\left[\frac{(n-D)^2}{8\delta^2G^2}-2C_F\delta G\right]\|u\|^2.
\tag{24}
$$

Take $\delta$ small before $\varepsilon$, and increase $n_0$. This leaves an excess $c_4G$ above the threshold throughout that core.

On the regular three-singleton tube, (15) makes the actual global scalar contraction zero. The same quantitative fast projection as in the earlier separated gluing therefore gives $q_3\ge c_\delta R$. On the noncommuting part, $q_3\ge cR^4-CR$. Both exceed the threshold at all $R\ge c_0R_*$ when $\varepsilon$ is sufficiently small. Slow-only frame partitions retain the exact zero contraction, just as in (8).

In each pair tube, the actual complementary compression still satisfies $QH_3Q\ge cR$ using ungauged nonnegativity, independently of (3). Choose $\varepsilon$ so this gives a gap of order $R$ above the threshold. The established restricted-input Schur estimate is then

$$
\mathfrak f_\tau[f]
\ge(1-CR^{-3})q_s[f]-\tau\|f\|^2-CR^{-2}\|f\|^2.
\tag{25}
$$

Its error is $C(\tau R^{-3}+R^{-2})$. Relative to the barrier in (23), this tends uniformly to zero for $R\ge c_0\delta G$: for $R\le G$ divide by $G$; for $R\ge G$ divide by $n^2/R^2$, giving $C[\tau/(n^2R)+n^{-2}]$. The unchanged complementary-minimizer norm estimate therefore supplies the full annular bound

$$
q_3[u]-\tau\|u\|^2
\ge c_5\min\{R,G,n^2/R^2\}\|u\|^2.
\tag{26}
$$

Since $R\ge c_0\delta G$, the minimum in (26) is at least a fixed multiple of $\min\{G,n^2/R^2\}$. The invariant bounded-overlap IMS partition costs $CR^{-2}$, and

$$
\frac{R^{-2}}{\min\{R,G,n^2/R^2\}}
=\frac1{\min\{R^3,GR^2,n^2\}}\longrightarrow0
$$

uniformly on the exterior. The core transition cost is absorbed by (24). This proves (21) on the physical form domain. The coefficient in its right side is strictly positive at every finite coordinate, so no threshold eigenvector or subthreshold spectrum is possible. The actual essential threshold from (15) identifies the bottom.

Finally (19) makes (20) hold for every sufficiently large first row at fixed tail, uniformly in the signs for which the threshold is positive. This proves (5). If a signed threshold is zero instead, nonnegativity excludes subthreshold spectrum and the accepted ordinary-singlet zero-mode theorem excludes a threshold eigenvector once $n>0$. Thus every fixed ordinary lower tail has only finitely many possible first rows carrying an at-or-below-own-threshold eigenstate, with no third-row cutoff.

## Scope

The larger physical reducing sum in (2) supplies precisely the uniform radius and kinetic control missing from the former numerical row cutoff. It does not say that the corresponding projection commutes with supercharges, nor that a charged fast complement obeys the physical coercivity. The SU(3) application uses ordinary symmetry throughout; its extraction and radial/shape cutoffs preserve that symmetry exactly. An exact-superspin extension would require a separate argument controlling the full ordinary charge orbit and each own threshold.

The fixed-tail conclusion does not bound the second row when it diverges. It also does not exclude above-threshold eigenvalues or decide the all-rank positive-point-spectrum assertion.
