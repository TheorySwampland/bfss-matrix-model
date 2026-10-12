# SU(3) neutral graph rotation obstruction

Date: 2026-10-12. Status: exact principal finite-occupation obstruction, including the exceptional conjugation sign, pending independent review. The unit [ENTRY.md](../ENTRY.md) was read in full. This note resolves the proposed triangular-root binding mechanism for fixed lower rows and large first two rows. It does not prove global nonbinding or absence of positive eigenstates.

## Result

Consider ordinary Spin(9) labels

$$
\lambda=(n,b,m,r),\qquad n\ge b\longrightarrow\infty,
\qquad m>4,\quad 0\le r\le m,
$$

with fixed lower rows. For the local Born–Oppenheimer interpretation assume that $n/b$ remains bounded. Put $d=m+r-4$ and let $D=2\lceil d/2\rceil$. The exact finite representation calculation is [Cartan fast cost](su3-cartan-fast-cost.md). For integral labels and conjugation sign $\chi$, set

$$
D_\chi=
\begin{cases}
d+2,&r=0,\ m\text{ even},\ \chi\ne(-1)^{n+b},\\
D,&\text{otherwise}.
\end{cases}
\tag{1}
$$

The accessible single-pair breakup coefficient is

$$
C_\chi=3\,2^{-2/3}D_\chi^{2/3}.
\tag{2}
$$

The companion [fixed-tail threshold](su3-fixed-tail-threshold.md) gives the corresponding leading asymptotic of the actual signed ordinary threshold, with an explicit channel upper trial. Every admitted fixed neutral occupation graph has principal energy at least $C_\chi b^{2/3}$. Every connected graph has a strictly greater coefficient. The same graph obstruction holds on the half-integral lattice with $D_\chi=D$, using its pair realization in the finite representation calculation; an actual threshold statement is limited to the lattices explicitly proved in the companion note.

In particular, the fixed-shape saving from a degree-three cycle against a degree-four pair does not give a binding trial after the center rotation is optimized. The proof also treats arbitrary mixtures of cycles and opposite-root pairs, rather than only the smallest triangle.

## Center kinetic energy

Use mass-normalized Cartan coordinates $X=[x\ y]\in\mathbb R^{9\times2}$, with Gram matrix $G=X^tX>0$ and eigenvalues $q_1\ge q_2>0$. The three cyclic root vectors $\alpha_i\in\mathbb R^2$ have length squared two, mutual angle $120$ degrees, and sum zero. The three center separations are

$$
d_i=|X\alpha_i|=\sqrt{\alpha_i^tG\alpha_i}.
\tag{3}
$$

The exact classical minimum kinetic energy with two nonzero spatial angular skew eigenvalues $n\ge b$ is

$$
T_{n,b}(q_1,q_2)=
\begin{cases}
\dfrac{(n+b)^2}{2(q_1+q_2)},&q_1/q_2\le n/b,\\[6pt]
\dfrac{n^2}{2q_1}+\dfrac{b^2}{2q_2},&q_1/q_2\ge n/b.
\end{cases}
\tag{4}
$$

For a derivation, write the angular matrix in the center-plane splitting as

$$
L=\begin{pmatrix}\ell J&B\\-B^t&0\end{pmatrix},\qquad K=BB^t.
$$

The prescribed eigenvalues imply $\ell^2+\operatorname{tr}K=n^2+b^2$ and $\det K=n^2b^2$. If $k$ is the larger eigenvalue of $K$, then $nb\le k\le n^2$. Minimizing the momentum at fixed $\ell,K$, and aligning the larger eigenvalue of $K$ with $q_1$, gives

$$
2T_{n,b}
=\min_{nb\le k\le n^2}
\frac{n^2+b^2+kq_2/q_1+(n^2b^2/k)q_1/q_2}{q_1+q_2}.
$$

The minimizer is $k=\min(nbq_1/q_2,n^2)$, which proves (4). In particular,

$$
\boxed{T_{n,b}(G)\ge T_{b,b}(G)=\frac{b^2}{2}\operatorname{tr}G^{-1}.}
\tag{5}
$$

This inequality retains possible support-plane rotation when $n>b$. Assuming orthogonal momentum planes without that minimization would overestimate the kinetic energy in the first branch of (4).

## Neutral graph

Let $n_i^+,n_i^-$ count quanta on the two orientations of root $i$. Exact torus neutrality says that all three differences are equal to one integer $h$. Thus, uniquely,

$$
n_i^+=p_i+h_+,\qquad n_i^-=p_i+h_-,\qquad p_i\ge0,
$$

where $h_\pm=(\pm h)_+$. Its total degree and exact fast energy are

$$
N=2\sum_i p_i+3|h|,\qquad
V_w(G)=2\sum_i p_id_i+|h|P,
\qquad P=d_1+d_2+d_3.
\tag{6}
$$

Each quantum is a bosonic or fermionic excitation counted from the supersymmetric neutral vacuum. The zero point cancels exactly. Bose and Fermi restrictions affect which graphs carry a requested representation, but cannot lower (6).

Define the scale-invariant shape cost

$$
c(w)=\inf_{G>0}
\sqrt{\frac{\operatorname{tr}G^{-1}}2}\,V_w(G).
\tag{7}
$$

It is superadditive under addition of weighted graphs, since the infimum of a sum is at least the sum of the infima. A single opposite-root pair has $c=2$: for $|\alpha|^2=2$,

$$
\frac12\operatorname{tr}G^{-1}\,\alpha^tG\alpha\ge1,
$$

with equality approached by sending the eigenvalue transverse to $\alpha$ to infinity.

A single oriented triangle has $c=\sqrt{18}$. Its center-triangle area is $A=\sqrt3\sqrt{\det G}/2$. Triangle isoperimetry and the arithmetic-geometric mean inequality give

$$
P^2\ge12\sqrt3A=18\sqrt{\det G},\qquad
\frac12\operatorname{tr}G^{-1}\ge\frac1{\sqrt{\det G}}.
$$

Both equalities hold for $G$ proportional to the identity, which is the equilateral shape. Applying superadditivity to (6) proves

$$
\boxed{c(w)\ge2\sum_i p_i+\sqrt{18}|h|
=N+(\sqrt{18}-3)|h|.}
\tag{8}
$$

Because $\sqrt{18}-3>1$, every odd degree satisfies

$$
c(w)>N+1.
\tag{9}
$$

For a connected pair-only graph, $c(w)>N$ as well. At every positive-definite $G$ the single-edge inequality is strict. Normalize $\operatorname{tr}G=1$. Connected occupied edges span the Cartan plane, so $V_w(G)$ stays bounded below by a positive constant as $G$ approaches its singular boundary, whereas $\operatorname{tr}G^{-1}$ diverges. Thus the infimum is attained in the interior and the strict pointwise inequality remains strict at its minimum.

## Scale and threshold comparison

For fixed shape, multiplying both center vectors by $s$ scales kinetic energy as $s^{-2}$ and fast energy as $s$. Equations (5) and (7) therefore imply

$$
\boxed{
\inf_{X,P_X}\{T+V_w\}
\ge3\,2^{-2/3}c(w)^{2/3}b^{2/3}.
}
\tag{10}
$$

A single edge with $D_\chi$ quanta has infimum exactly (2), approached by sending its free Jacobi radius to infinity. This is the $2+1$ breakup geometry, not a finite center configuration.

Every admitted fiber has $N\ge d$. Outside the exceptional sign in (1), the minimal accessible pair has even degree $D$. If $N$ is even, $N\ge D$ and (8) gives $c\ge D$, strictly for a connected graph. If $N$ is odd, $N\ge D-1$ and (9) gives $c>D$.

For the exceptional sign, $r=0$, $m$ is even, and $d=m-4$ is even. At $N=d$, saturation of the first Spin(7) weight forces the slow type $(4,0,0)$ and every fast quantum to be a highest vector boson. Each pair-only occupation pattern consequently has the unique sign $(-1)^{n+b}$. To attain the opposite sign at degree $d$, a graph must have nonzero circulation. The parity in (6) then forces $|h|\ge2$, and

$$
c(w)\ge d+2(\sqrt{18}-3)>d+2=D_\chi.
$$

At degree $d+1$, (9) again gives $c>D_\chi$. All larger degrees follow the ordinary even/odd argument. The opposite sign is actually available on a single edge at degree $d+2$: its highest fast type $(d+2,0,0)$ couples to a slow $(2,0,0)$ carrying either normalizer sign. The latter copies are furnished by the two slow Clifford modules, using their vector components from $44$ and $84$. Their Cartan product is $(m,0,0)$. Thus the sign correction has been imposed on both sides of the energy comparison.

For the original example $\lambda=(n,n,7,0)$, the pure triangle has

$$
E_\triangle=3(9/2)^{1/3}n^{2/3},\qquad
E_{\mathrm{edge},4}=3\,2^{2/3}n^{2/3},
$$

and the ratio is $(9/8)^{1/3}>1$. Unequal first rows only increase the triangle lower bound relative to the same edge coefficient by (5).

## Actual trial scope

The graph inequality is an exact principal-energy statement. It is stable under the local Born–Oppenheimer error for prepared trial families with bounded occupation and center shape in a fixed compact subset of the regular rank-two Cartan region. To see the scales, set $R=b^{2/3}$, write the centers as $C=Rc$, and normal coordinates as $Y=R^{-1/2}z$. Fixed oscillator moments give

$$
RY^3=O(R^{-1/2}),\qquad
Y=O(R^{-1/2}),\qquad
Y^4=O(R^{-2}).
$$

These control, respectively, the cubic bosonic interaction, linear-normal Yukawa correction, and transverse quartic interaction. On energy-$O(R)$ families, $|D_C|=O(R^{1/2})$. Metric, density, and Berry corrections are then $O(R^{-1/2})$ or smaller on a compact regular shape set. Finite slow and fast angular representations change the large labels by $O(1)$, so the angular kinetic coefficient changes by $O(b/R^2)=O(b^{-1/3})$. The principal angular variational symbol is (4); its fixed finite-fiber angular quantization has the same leading coefficient. Superpositions within a fixed occupation cutoff cannot evade the minimum graph energy because the leading oscillator is diagonal by occupation.

Consequently no such connected finite-occupation trial has a leading coefficient below the actual accessible threshold. For each fixed connected graph the strict geometric gap dominates these local errors as $b\to\infty$.

The statement does not cover occupation tending to infinity with $b$, shape approaching a collision stratum with $b$, or all effects of eliminating other oscillator bands. A uniform global lower comparison across those regimes is still needed to prove nonbinding. An exact superspin restriction also requires its own finite Clifford recoupling; an ordinary signed-sector result is not automatically assigned the same fixed-tail coefficient in superspin variables.
